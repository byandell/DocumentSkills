# Plotly Legend Debouncer & Safe Iframe Embedding

Use these patterns when faceted Plotly figures suffer single- vs. double-click legend race conditions, or when embedding large interactive HTML widgets inside `embed-resources: true` RevealJS slides.

## 1. Plotly Legend Debouncer (250 ms Window)

Save as `legend_debouncer.html` and attach via `_quarto.yml` (`format: html: include-after-body: legend_debouncer.html`) so **every** `.plotly-graph-div` on every page is protected:

```html
<script>
(function() {
  function attachDebouncedLegend(gd) {
    if (!gd || !gd.on || gd._debouncedLegendAttached) return;
    gd._debouncedLegendAttached = true;
    var clickTimer = null, clickCount = 0, lastGroup = null, lastCurve = null;

    function toggleGroup(group, curveNumber) {
      var cur = gd.data[curveNumber] ? gd.data[curveNumber].visible : true;
      var next = (cur === 'legendonly') ? true : 'legendonly';
      var vis = gd.data.map(function(t, i) {
        var match = (group !== null && group !== undefined && group !== '')
          ? (t.legendgroup === group) : (i === curveNumber);
        return match ? next : (t.visible !== undefined ? t.visible : true);
      });
      Plotly.restyle(gd, { visible: vis });
    }

    function isolateGroup(group, curveNumber) {
      var othersVisible = gd.data.some(function(t, i) {
        var match = (group !== null && group !== undefined && group !== '')
          ? (t.legendgroup === group) : (i === curveNumber);
        return !match && t.visible !== 'legendonly' && t.visible !== false;
      });
      var vis = gd.data.map(function(t, i) {
        var match = (group !== null && group !== undefined && group !== '')
          ? (t.legendgroup === group) : (i === curveNumber);
        if (!othersVisible) return true;
        return match ? true : 'legendonly';
      });
      Plotly.restyle(gd, { visible: vis });
    }

    gd.on('plotly_legendclick', function(e) {
      var t = gd.data[e.curveNumber];
      var grp = t ? t.legendgroup : null;
      clickCount++;
      if (clickCount === 1) {
        lastGroup = grp; lastCurve = e.curveNumber;
        clickTimer = setTimeout(function() {
          clickCount = 0; toggleGroup(lastGroup, lastCurve);
        }, 250);
      } else {
        clearTimeout(clickTimer); clickCount = 0;
        isolateGroup(grp, e.curveNumber);
      }
      return false; // suppress native single-click
    });
    gd.on('plotly_legenddoubleclick', function() { return false; });
  }

  function scan() {
    document.querySelectorAll('.plotly-graph-div').forEach(attachDebouncedLegend);
  }
  window.addEventListener('load', scan);
  setInterval(scan, 1000);
})();
</script>
```

## 2. RevealJS `embed-resources: true` Iframe Data-URI Fix

Pandoc base64-inlines static `<iframe src="images/widget.html">` into `data:text/html;base64,...`, which browsers block for multi-MB widgets. Leave `src` empty and assign it dynamically at runtime so Pandoc keeps the external relative file intact:

```html
<iframe id="plotly-frame" style="width:100%; height:540px; border:none;"></iframe>
<script>
  document.getElementById("plotly-frame").src = "images/widget.html";
</script>
```
