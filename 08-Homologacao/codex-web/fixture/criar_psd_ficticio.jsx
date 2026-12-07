#target photoshop
// Gera um PSD FICTICIO de landing page para homologar o fluxo PSD -> Web.
// Nao abre, nao altera e nao fecha documentos que ja existiam.
(function () {
  var OUT = "D:/HUB_HOMOLOG_CODEX/fixture";
  if (app.documents.length > 0) { return "ABORTADO: ha documentos abertos no Photoshop"; }
  app.displayDialogs = DialogModes.NO;
  var ruler = app.preferences.rulerUnits, typ = app.preferences.typeUnits;
  app.preferences.rulerUnits = Units.PIXELS;
  app.preferences.typeUnits = TypeUnits.PIXELS;
  var W = 1440, H = 2000;
  var doc = app.documents.add(W, H, 72, "lp-ficticia", NewDocumentMode.RGB, DocumentFill.WHITE);

  function color(hex) { var c = new SolidColor(); c.rgb.hexValue = hex; return c; }
  function group(name) { var g = doc.layerSets.add(); g.name = name; return g; }
  function rect(parent, name, x, y, w, h, hex) {
    var l = doc.artLayers.add(); l.name = name; l.move(parent, ElementPlacement.INSIDE);
    doc.activeLayer = l;
    doc.selection.select([[x, y], [x + w, y], [x + w, y + h], [x, y + h]]);
    doc.selection.fill(color(hex)); doc.selection.deselect(); return l;
  }
  function text(parent, name, str, x, y, size, font, hex, boxW, boxH, leading) {
    var l = doc.artLayers.add(); l.kind = LayerKind.TEXT; l.name = name;
    l.move(parent, ElementPlacement.INSIDE); doc.activeLayer = l;
    var t = l.textItem;
    if (boxW) { t.kind = TextType.PARAGRAPHTEXT; }
    t.font = font; t.size = new UnitValue(size, "px"); t.color = color(hex);
    t.position = [new UnitValue(x, "px"), new UnitValue(y, "px")];
    if (boxW) { t.width = new UnitValue(boxW, "px"); t.height = new UnitValue(boxH, "px"); }
    if (leading) { t.useAutoLeading = false; t.leading = new UnitValue(leading, "px"); }
    t.contents = str; return l;
  }

  var bg = group("00 Fundo");
  rect(bg, "fundo creme", 0, 0, W, H, "F4EFE6");

  var hero = group("01 Hero");
  var foto = rect(hero, "foto-fachada (ficticia)", 0, 120, W, 760, "2F4A43");
  rect(hero, "volume casa", 780, 360, 520, 520, "C9A47A");
  rect(hero, "janela", 860, 460, 180, 220, "8FB3C4");
  rect(hero, "porta", 1100, 560, 120, 320, "4A352A");
  text(hero, "titulo", "Sua casa pronta\rem outro ritmo", 120, 380, 72, "Georgia-Bold", "FFFFFF", 0, 0, 84);
  text(hero, "subtitulo", "Exemplo fictício para testar a reconstrução em HTML.", 120, 570, 24, "ArialMT", "E8E1D3");
  rect(hero, "botao-fundo", 120, 630, 300, 72, "E4572E");
  text(hero, "botao-texto", "AGENDAR VISITA", 168, 675, 22, "Arial-BoldMT", "FFFFFF");

  var topo = group("02 Topo");
  rect(topo, "barra", 0, 0, W, 120, "FFFFFF");
  rect(topo, "logo-simbolo", 120, 36, 48, 48, "E4572E");
  text(topo, "logo-nome", "CASA EXEMPLO", 184, 70, 28, "Arial-BoldMT", "1F2B27");

  var ben = group("03 Beneficios");
  text(ben, "titulo-secao", "Por que escolher", 120, 1030, 48, "Georgia-Bold", "1F2B27");
  var nomes = ["Prazo curto", "Conforto", "Garantia"];
  for (var i = 0; i < 3; i++) {
    var x = 120 + i * 416;
    rect(ben, "card " + (i + 1), x, 1100, 368, 300, "FFFFFF");
    rect(ben, "icone " + (i + 1), x + 32, 1132, 56, 56, "E4572E");
    text(ben, "card " + (i + 1) + " titulo", nomes[i], x + 32, 1245, 28, "Arial-BoldMT", "1F2B27");
    text(ben, "card " + (i + 1) + " texto", "Texto fictício com acentuação: informação, atenção e ação.", x + 32, 1270, 18, "ArialMT", "4B5A55", 304, 100, 28);
  }

  var cta = group("04 Chamada final");
  rect(cta, "faixa", 0, 1500, W, 500, "1F2B27");
  text(cta, "chamada", "Venha conhecer de perto", 120, 1700, 56, "Georgia-Bold", "FFFFFF");
  rect(cta, "botao2-fundo", 120, 1770, 300, 72, "E4572E");
  text(cta, "botao2-texto", "FALAR AGORA", 190, 1815, 22, "Arial-BoldMT", "FFFFFF");

  var pop = group("99 Popup promocional");
  rect(pop, "popup-caixa", 420, 500, 600, 400, "FFFFFF");
  text(pop, "popup-titulo", "Condição fictícia", 480, 620, 40, "Georgia-Bold", "1F2B27");
  pop.visible = false;

  var psd = new File(OUT + "/lp-ficticia.psd");
  var opt = new PhotoshopSaveOptions(); opt.layers = true; opt.embedColorProfile = true;
  doc.saveAs(psd, opt, true, Extension.LOWERCASE);
  var png = new File(OUT + "/referencia.png");
  var po = new PNGSaveOptions(); doc.saveAs(png, po, true, Extension.LOWERCASE);
  doc.close(SaveOptions.DONOTSAVECHANGES);
  app.preferences.rulerUnits = ruler; app.preferences.typeUnits = typ;
  return "OK " + psd.fsName + " " + png.fsName;
})();
