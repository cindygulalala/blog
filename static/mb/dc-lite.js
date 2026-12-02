/* MoveBench 页面运行时：渲染 <template id="mb-tpl"> 中的模板（{{ }} 插值、sc-for 循环、sc-if 条件、事件与 ref），
 * 并以就地比对（morph）的方式更新预渲染好的 DOM，保持输入框焦点与动画状态。 */
(function () {
  'use strict';
  var SVG = 'http://www.w3.org/2000/svg';
  var WHOLE = /^\s*\{\{([^}]*)\}\}\s*$/;
  var ANY = /\{\{([^}]*)\}\}/g;

  function DCLogic(props) { this.props = props || {}; this.state = {}; }
  DCLogic.prototype.setState = function (patch) {
    var p = typeof patch === 'function' ? patch(this.state, this.props) : patch;
    this.state = Object.assign({}, this.state, p);
    if (this._schedule) this._schedule();
  };
  DCLogic.prototype.forceUpdate = function () { if (this._schedule) this._schedule(); };
  window.DCLogic = DCLogic;

  function lookup(path, scopes) {
    path = path.trim();
    if (path === 'true') return true;
    if (path === 'false') return false;
    if (path === 'null') return null;
    if (/^-?\d+(\.\d+)?$/.test(path)) return Number(path);
    if (/^'.*'$|^".*"$/.test(path)) return path.slice(1, -1);
    var parts = path.split('.');
    for (var i = scopes.length - 1; i >= 0; i--) {
      var s = scopes[i];
      if (s && Object.prototype.hasOwnProperty.call(s, parts[0])) {
        var v = s[parts[0]];
        for (var k = 1; k < parts.length; k++) { if (v == null) return undefined; v = v[parts[k]]; }
        return v;
      }
    }
    return undefined;
  }
  function interp(str, scopes) {
    return str.replace(ANY, function (m, p) { var v = lookup(p, scopes); return v == null ? '' : String(v); });
  }

  function build(nodes, scopes, out) {
    for (var i = 0; i < nodes.length; i++) {
      var n = nodes[i];
      if (n.nodeType === 3) {
        // 与 JSX 一致：只含换行缩进的空白文本是排版用的，不输出
        if (/^\s*$/.test(n.data) && n.data.indexOf('\n') >= 0) continue;
        out.push(document.createTextNode(n.data.indexOf('{{') >= 0 ? interp(n.data, scopes) : n.data));
        continue;
      }
      if (n.nodeType !== 1) continue;
      var tag = n.localName;
      if (tag === 'template' && n.hasAttribute('sc-for')) {
        var lm = WHOLE.exec(n.getAttribute('list') || '');
        var list = lm ? lookup(lm[1], scopes) : null;
        var as = n.getAttribute('as') || 'item';
        if (list && list.length) {
          for (var j = 0; j < list.length; j++) {
            var sc = {}; sc[as] = list[j]; sc.$index = j;
            build(n.content.childNodes, scopes.concat([sc]), out);
          }
        }
        continue;
      }
      if (tag === 'template' && n.hasAttribute('sc-if')) {
        var vm = WHOLE.exec(n.getAttribute('value') || '');
        if (vm && lookup(vm[1], scopes)) build(n.content.childNodes, scopes, out);
        continue;
      }
      var el = n.namespaceURI === SVG ? document.createElementNS(SVG, n.localName) : document.createElement(n.localName);
      var attrs = n.attributes;
      for (var a = 0; a < attrs.length; a++) {
        var name = attrs[a].name, val = attrs[a].value;
        if (name.indexOf('hint-') === 0) continue;
        var m = WHOLE.exec(val);
        if (name === 'ref') { if (m) { var rf = lookup(m[1], scopes); if (typeof rf === 'function') el.__ref = rf; } continue; }
        if (name.length > 2 && name.slice(0, 2) === 'on') {
          if (m) { el.__on = el.__on || {}; el.__on[name.slice(2).toLowerCase()] = lookup(m[1], scopes); }
          continue;
        }
        var v = m ? lookup(m[1], scopes) : (val.indexOf('{{') >= 0 ? interp(val, scopes) : val);
        if (v === false || v == null) continue;
        if (name === 'value' && (n.localName === 'input' || n.localName === 'textarea')) el.__value = String(v);
        if (attrs[a].namespaceURI) el.setAttributeNS(attrs[a].namespaceURI, name, String(v));
        else el.setAttribute(name, String(v));
      }
      var kids = [];
      build((n.localName === 'template' ? n.content : n).childNodes, scopes, kids);
      for (var c = 0; c < kids.length; c++) el.appendChild(kids[c]);
      out.push(el);
    }
  }

  function dispatch(e) { var h = this.__on && this.__on[e.type]; if (typeof h === 'function') h(e); }
  function wireOne(el) {
    if (el.nodeType !== 1) return;
    if (el.__on) {
      el.__wired = el.__wired || {};
      for (var t in el.__on) { if (!el.__wired[t]) { el.addEventListener(t, dispatch); el.__wired[t] = true; } }
    }
    if (el.__ref && el.__refDone !== el.__ref) { el.__refDone = el.__ref; el.__ref(el); }
  }
  function wireTree(el) {
    if (el.nodeType !== 1) return;
    wireOne(el);
    for (var i = 0; i < el.childNodes.length; i++) wireTree(el.childNodes[i]);
  }
  function same(a, b) {
    if (a.nodeType !== b.nodeType) return false;
    if (a.nodeType === 1) return a.localName === b.localName && a.namespaceURI === b.namespaceURI;
    return true;
  }
  function patch(oldEl, newEl) {
    if (oldEl.nodeType === 3) { if (oldEl.data !== newEl.data) oldEl.data = newEl.data; return; }
    if (oldEl.nodeType !== 1) return;
    var i, na = newEl.attributes, oa = oldEl.attributes;
    for (i = oa.length - 1; i >= 0; i--) { if (!newEl.hasAttribute(oa[i].name)) oldEl.removeAttribute(oa[i].name); }
    for (i = 0; i < na.length; i++) {
      if (na[i].name === 'value' && oldEl === document.activeElement) continue;
      if (oldEl.getAttribute(na[i].name) !== na[i].value) oldEl.setAttribute(na[i].name, na[i].value);
    }
    oldEl.__on = newEl.__on;
    oldEl.__ref = newEl.__ref;
    if (newEl.__value != null && oldEl !== document.activeElement && oldEl.value !== newEl.__value) oldEl.value = newEl.__value;
    wireOne(oldEl);
    morphChildren(oldEl, Array.prototype.slice.call(newEl.childNodes));
  }
  function morphChildren(parent, newKids) {
    var old = Array.prototype.slice.call(parent.childNodes);
    var i;
    for (i = 0; i < newKids.length; i++) {
      var nn = newKids[i], on = old[i];
      if (on && same(on, nn)) patch(on, nn);
      else if (on) { parent.replaceChild(nn, on); wireTree(nn); }
      else { parent.appendChild(nn); wireTree(nn); }
    }
    for (i = old.length - 1; i >= newKids.length; i--) parent.removeChild(old[i]);
  }

  window.MBMount = function (Comp, tplSel, appSel) {
    var tpl = document.querySelector(tplSel);
    var app = document.querySelector(appSel);
    var inst = new Comp({});
    var scheduled = false;
    function render() {
      scheduled = false;
      var out = [];
      build(tpl.content.childNodes, [inst.renderVals()], out);
      morphChildren(app, out);
    }
    inst._schedule = function () { if (!scheduled) { scheduled = true; Promise.resolve().then(render); } };
    render();
    if (window.MB_PRERENDER) return;
    if (typeof inst.componentDidMount === 'function') inst.componentDidMount();
    window.addEventListener('pagehide', function () { if (typeof inst.componentWillUnmount === 'function') inst.componentWillUnmount(); });
  };
})();
