/**
 * IFM Film Institute: saves every website form to this Google Sheet.
 *
 * SET UP (once)
 * 1. Open a new Google Sheet > Extensions > Apps Script.
 * 2. Delete what is there, paste this whole file, and save.
 * 3. Choose "setupSheet" in the toolbar, press Run, and allow access.
 * 4. Deploy > New deployment > Web app.
 *      Execute as: Me
 *      Who has access: Anyone
 * 5. Copy the Web app URL (it ends in /exec). The website needs that URL.
 *
 * If you change this code later: Deploy > Manage deployments > Edit >
 * Version: New version > Deploy. The URL stays the same.
 *
 * You can move columns or add your own. Please don't rename the headings below.
 */

var TIMEZONE = 'Asia/Kolkata';
var STATUSES = ['New', 'Contacted', 'Follow up', 'Done', 'Not interested'];

// Each tab: [heading, field sent by the website, column width]
var TABS = {
  Enquiries: [
    ['Received', '_received', 150], ['Status', '_status', 115], ['Name', 'name', 170],
    ['Phone', 'phone', 120], ['Email', 'email', 220], ['Course', 'course', 190],
    ['Batch', 'batch', 150], ['Experience', 'experience', 150], ['Best time to call', 'contact_time', 140],
    ['Parent / guardian', 'parent', 160], ["Child's age", 'age', 90], ['Message', 'message', 320],
    ['Consent', 'consent', 80], ['Page', 'page', 200], ['Form', 'form', 150], ['Notes', '', 260]
  ],
  Casting: [
    ['Received', '_received', 150], ['Status', '_status', 115], ['Name', 'name', 170],
    ['Company', 'company', 190], ['Phone', 'phone', 120], ['Email', 'email', 220],
    ['Project type', 'project', 150], ['Shoot date', 'date', 110], ['Talent needed', 'talent', 340],
    ['Consent', 'consent', 80], ['Page', 'page', 200], ['Notes', '', 260]
  ],
  Alumni: [
    ['Received', '_received', 150], ['Status', '_status', 115], ['Name', 'name', 170],
    ['Phone', 'phone', 120], ['Course at IFM', 'course', 190], ['Batch year', 'batch_year', 100],
    ['Their work', 'message', 380], ['Consent to feature', 'consent', 140], ['Page', 'page', 200], ['Notes', '', 260]
  ],
  Newsletter: [
    ['Received', '_received', 150], ['Email', 'email', 260], ['Page', 'page', 220]
  ]
};

/** Creates and formats all the tabs. Safe to run again: it never deletes enquiries. */
function setupSheet() {
  var ss = SpreadsheetApp.getActiveSpreadsheet() || SpreadsheetApp.create('IFM Website Enquiries');
  PropertiesService.getScriptProperties().setProperty('SHEET_ID', ss.getId());
  ss.setSpreadsheetTimeZone(TIMEZONE);

  Object.keys(TABS).forEach(function (name) {
    var sheet = ss.getSheetByName(name) || ss.insertSheet(name);
    addMissingHeadings(sheet, name);

    var headings = readHeadings(sheet);
    sheet.setFrozenRows(1);
    sheet.setRowHeight(1, 34);
    sheet.getRange(1, 1, 1, headings.length)
      .setFontWeight('bold').setFontColor('#ffffff').setBackground('#111111').setVerticalAlignment('middle');

    TABS[name].forEach(function (col) {
      var at = headings.indexOf(col[0]) + 1;
      var rows = Math.max(sheet.getMaxRows() - 1, 1);
      var range = sheet.getRange(2, at, rows, 1);
      sheet.setColumnWidth(at, col[2]);
      range.setVerticalAlignment('top');
      if (col[1] === '_received') range.setNumberFormat('dd mmm yyyy, hh:mm am/pm');
      if (col[1] === 'date') range.setNumberFormat('dd mmm yyyy');
      if (col[1] === 'message' || col[1] === 'talent' || col[0] === 'Notes') range.setWrap(true);
      if (col[1] === '_status') {
        range.setDataValidation(SpreadsheetApp.newDataValidation()
          .requireValueInList(STATUSES, true).setAllowInvalid(true).build());
      }
    });
  });

  // Remove the blank tab that Google adds to new sheets
  ss.getSheets().forEach(function (sheet) {
    if (!TABS[sheet.getName()] && sheet.getLastRow() === 0 && /^Sheet\d+$/.test(sheet.getName())) ss.deleteSheet(sheet);
  });
  Logger.log('Sheet is ready: ' + ss.getUrl());
}

/** Adds an "IFM" menu to the sheet. */
function onOpen() {
  SpreadsheetApp.getUi().createMenu('IFM').addItem('Set up sheet', 'setupSheet').addToUi();
}

/** Open the web app URL in a browser to check that it is live. */
function doGet() {
  return reply({ ok: true, message: 'IFM forms are connected.' });
}

/** Receives a form from the website. */
function doPost(e) {
  var lock = LockService.getScriptLock();
  try {
    var data = JSON.parse(e.postData.contents);
    var tab = tabFor(data.form);
    if (!tab) return reply({ ok: false, error: 'Unknown form' });
    if (!hasContact(tab, data)) return reply({ ok: false, error: 'Missing contact details' });

    lock.waitLock(15000); // two people submitting together must not share a row
    var ss = openSheet();
    var sheet = ss.getSheetByName(tab) || ss.insertSheet(tab);
    addMissingHeadings(sheet, tab);

    var fields = {};
    TABS[tab].forEach(function (col) { fields[col[0]] = col[1]; });
    sheet.appendRow(readHeadings(sheet).map(function (heading) {
      return valueFor(fields[heading], data);
    }));
    SpreadsheetApp.flush();
    return reply({ ok: true });
  } catch (err) {
    console.error(err);
    return reply({ ok: false, error: 'Could not save' });
  } finally {
    lock.releaseLock();
  }
}

/* ---------- helpers ---------- */

function tabFor(form) {
  form = String(form || '');
  if (form === 'contact' || form.indexOf('enquiry-') === 0) return 'Enquiries';
  if (form === 'casting') return 'Casting';
  if (form === 'alumni') return 'Alumni';
  if (form === 'newsletter') return 'Newsletter';
  return '';
}

function hasContact(tab, data) {
  if (tab === 'Newsletter') return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(String(data.email || ''));
  return !!String(data.name || '').trim() && String(data.phone || '').replace(/\D/g, '').length >= 10;
}

function valueFor(field, data) {
  if (!field) return '';
  if (field === '_received') return new Date();
  if (field === '_status') return STATUSES[0];
  var value = String(data[field] == null ? '' : data[field]).trim().slice(0, 3000);
  if (!value) return '';
  if (field === 'phone') value = value.replace(/\D/g, '').slice(-10);
  if (field === 'date' && /^\d{4}-\d{2}-\d{2}$/.test(value)) return value;
  if (field === 'age' && /^\d{1,2}$/.test(value)) return Number(value);
  // The leading apostrophe is hidden in the sheet. It keeps text as text, so
  // nobody can send a formula through a form.
  return "'" + value;
}

function openSheet() {
  var id = PropertiesService.getScriptProperties().getProperty('SHEET_ID');
  return id ? SpreadsheetApp.openById(id) : SpreadsheetApp.getActiveSpreadsheet();
}

function readHeadings(sheet) {
  var last = sheet.getLastColumn();
  return last ? sheet.getRange(1, 1, 1, last).getValues()[0].map(String) : [];
}

function addMissingHeadings(sheet, tab) {
  var have = readHeadings(sheet);
  var missing = TABS[tab].map(function (col) { return col[0]; })
    .filter(function (heading) { return have.indexOf(heading) === -1; });
  if (!missing.length) return;
  var extra = have.length + missing.length - sheet.getMaxColumns();
  if (extra > 0) sheet.insertColumnsAfter(sheet.getMaxColumns(), extra);
  sheet.getRange(1, have.length + 1, 1, missing.length).setValues([missing]);
}

function reply(body) {
  return ContentService.createTextOutput(JSON.stringify(body)).setMimeType(ContentService.MimeType.JSON);
}
