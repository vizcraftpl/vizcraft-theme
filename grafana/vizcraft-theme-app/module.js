/* Vizcraft theme: preloaded app plugin whose only job is to add the stylesheet. */
define(["@grafana/data"], function (data) {
  "use strict";
  var id = "vizcraft-theme-css";
  if (!document.getElementById(id)) {
    var base = window.__grafana_public_path__ || "/public/";
    var link = document.createElement("link");
    link.id = id;
    link.rel = "stylesheet";
    link.href = base + "plugins/vizcraft-theme-app/vizcraft.css?v=1.0.0";
    document.head.appendChild(link);
  }
  return { plugin: new data.AppPlugin() };
});
