/**
 * IFM Film Institute: saves every website form to one Google Sheet tab.
 *
 * SET UP
 * 1. Delete any old code here, paste this whole file, and save.
 * 2. Choose "setupSheet" in the toolbar, press Run, and allow access.
 * 3. Choose "testEntry", press Run. A test row should appear in the sheet.
 * 4. Deploy > New deployment > gear icon > Web app.
 *      Execute as: Me
 *      Who has access: Anyone      (not "Anyone with Google account")
 * 5. Copy the Web app URL (it ends in /exec). The website needs that URL.
 *
 * If you change this code later: Deploy > Manage deployments > pencil >
 * Version: New version > Deploy. The URL stays the same.
 *
 * You can move columns or add your own. Please don't rename the headings.
 */

var SHEET_ID = '1LVEpQWts8FZf0JtXg714CM872Pn7YWmHAOYBouWK1dg';
var SHEET_NAME = 'Sheet1';
var TIMEZONE = 'Asia/Kolkata';
var STATUSES = ['New', 'Contacted', 'Follow up', 'Done', 'Not interested'];

// [heading, field sent by the website, column width]
var COLUMNS = [
  ['Received', '_received', 160],
  ['Status', '_status', 115],
  ['Form type', '_type', 130],
  ['Name', 'name', 170],
  ['Phone', 'phone', 120],
  ['Email', 'email', 220],
  ['Course', 'course', 190],
  ['Batch', 'batch', 150],
  ['Experience', 'experience', 150],
  ['Best time to call', 'contact_time', 140],
  ['Parent / guardian', 'parent', 160],
  ["Child's age", 'age', 90],
  ['Message', 'message', 320],
  ['Company', 'company', 180],
  ['Project type', 'project', 150],
  ['Shoot date', 'date', 110],
  ['Talent needed', 'talent', 300],
  ['Batch year', 'batch_year', 100],
  ['Consent', 'consent', 80],
  ['Page', 'page', 200],
  ['Form', 'form', 150],
  ['Notes', '', 260]
];

/** Adds the headings and formatting. Safe to run again: it never deletes entries. */
function setupSheet() {
  var ss = SpreadsheetApp.openById(SHEET_ID);
  ss.setSpreadsheetTimeZone(TIMEZONE);
  var sheet = getSheet(ss);
  var headings = addMissingHeadings(sheet);

  sheet.setFrozenRows(1);
  sheet.setRowHeight(1, 34);
  sheet.getRange(1, 1, 1, headings.length)
    .setFontWeight('bold').setFontColor('#ffffff').setBackground('#111111').setVerticalAlignment('middle');

  var rows = Math.max(sheet.getMaxRows() - 1, 1);
  COLUMNS.forEach(function (col) {
    var at = headings.indexOf(col[0]) + 1;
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
  Logger.log('Sheet is ready: ' + ss.getUrl());
}

/** Adds one test row, so you can check saving before you deploy. */
function testEntry() {
  save({ form: 'contact', name: 'TEST - please delete', phone: '9876543210', email: 'test@example.com',
         course: 'Film Acting Course', message: 'Test entry from Apps Script', page: 'Apps Script' });
  Logger.log('Test row added. Check the last row of ' + SHEET_NAME + '.');
}

/** Open the web app URL in a browser to check that it is live. */
function doGet() {
  try {
    getSheet(SpreadsheetApp.openById(SHEET_ID));
    return reply({ ok: true, message: 'IFM forms are connected.' });
  } catch (err) {
    console.error(err);
    return reply({ ok: false, message: 'The script is live but cannot open the sheet.' });
  }
}

/** Receives a form from the website. */
function doPost(e) {
  try {
    var data = JSON.parse(e.postData.contents);
    var type = formType(data.form);
    if (!type) return reply({ ok: false, error: 'Unknown form' });
    if (!hasContact(type, data)) return reply({ ok: false, error: 'Missing contact details' });
    save(data);
    return reply({ ok: true });
  } catch (err) {
    console.error(err);
    return reply({ ok: false, error: 'Could not save' });
  }
}

/* ---------- helpers ---------- */

function save(data) {
  var lock = LockService.getScriptLock();
  lock.waitLock(15000); // two people submitting together must not share a row
  try {
    var sheet = getSheet(SpreadsheetApp.openById(SHEET_ID));
    var fields = {};
    COLUMNS.forEach(function (col) { fields[col[0]] = col[1]; });
    sheet.appendRow(addMissingHeadings(sheet).map(function (heading) {
      return valueFor(fields[heading], data);
    }));
    SpreadsheetApp.flush();
  } finally {
    lock.releaseLock();
  }
}

function formType(form) {
  form = String(form || '');
  if (form === 'contact') return 'Contact page';
  if (form.indexOf('enquiry-') === 0) return 'Course enquiry';
  if (form === 'casting') return 'Casting brief';
  if (form === 'alumni') return 'Alumni';
  if (form === 'newsletter') return 'Newsletter';
  return '';
}

function hasContact(type, data) {
  if (type === 'Newsletter') return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(String(data.email || ''));
  return !!String(data.name || '').trim() && String(data.phone || '').replace(/\D/g, '').length >= 10;
}

function valueFor(field, data) {
  if (!field) return '';
  if (field === '_received') return new Date();
  if (field === '_status') return STATUSES[0];
  if (field === '_type') return formType(data.form);
  var value = String(data[field] == null ? '' : data[field]).trim().slice(0, 3000);
  if (!value) return '';
  if (field === 'phone') value = value.replace(/\D/g, '').slice(-10);
  if (field === 'date' && /^\d{4}-\d{2}-\d{2}$/.test(value)) return value;
  if (field === 'age' && /^\d{1,2}$/.test(value)) return Number(value);
  // The leading apostrophe is hidden in the sheet. It keeps text as text, so
  // nobody can send a formula through a form.
  return "'" + value;
}

function getSheet(ss) {
  return ss.getSheetByName(SHEET_NAME) || ss.insertSheet(SHEET_NAME);
}

/** Adds any heading that isn't there yet and returns the full heading row. */
function addMissingHeadings(sheet) {
  var last = sheet.getLastColumn();
  var have = last ? sheet.getRange(1, 1, 1, last).getValues()[0].map(String) : [];
  var missing = COLUMNS.map(function (col) { return col[0]; })
    .filter(function (heading) { return have.indexOf(heading) === -1; });
  if (!missing.length) return have;
  var extra = have.length + missing.length - sheet.getMaxColumns();
  if (extra > 0) sheet.insertColumnsAfter(sheet.getMaxColumns(), extra);
  sheet.getRange(1, have.length + 1, 1, missing.length).setValues([missing]);
  return have.concat(missing);
}

function reply(body) {
  return ContentService.createTextOutput(JSON.stringify(body)).setMimeType(ContentService.MimeType.JSON);
}
