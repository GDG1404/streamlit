// Maakt dist/studieoverzicht.pdf van de pagina #overzicht in dist/index.html.
// Gebruik: node maak_pdf.js   (na python3 build.py; vraagt Playwright met Chromium)
const path = require("path");
const { chromium } = require("playwright");

(async () => {
  const html = path.join(__dirname, "dist", "index.html");
  const uit = path.join(__dirname, "dist", "studieoverzicht.pdf");
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.emulateMedia({ media: "print", colorScheme: "light" });
  await page.goto("file://" + html + "#overzicht");
  await page.waitForSelector(".ov-antwoorden");
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({
    path: uit,
    format: "A4",
    printBackground: true,
    margin: { top: "14mm", bottom: "16mm", left: "13mm", right: "13mm" },
    displayHeaderFooter: true,
    headerTemplate: "<div></div>",
    footerTemplate:
      '<div style="width:100%;font-size:8px;color:#666;padding:0 13mm;display:flex;justify-content:space-between;font-family:sans-serif">' +
      '<span>Python op papier · Studieoverzicht computationeel denken</span>' +
      '<span>pagina <span class="pageNumber"></span> van <span class="totalPages"></span></span></div>',
  });
  await browser.close();
  console.log("Geschreven: " + uit);
})();
