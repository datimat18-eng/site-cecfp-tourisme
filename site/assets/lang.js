/* CECFP – bascule de langue FR | EN.
   Le français reste la langue d'origine des pages ; en anglais, les textes sont
   remplacés à l'affichage à partir du dictionnaire /assets/i18n/en.json.
   Choix mémorisé dans le navigateur ; ?lang=en ou ?lang=fr force la langue. */
(function(){
  var KEY='cecfp_lang', DICT='/assets/i18n/en.json?v=1';
  function get(){try{return localStorage.getItem(KEY)}catch(e){return null}}
  function set(v){try{localStorage.setItem(KEY,v)}catch(e){}}
  var q=(location.search.match(/[?&]lang=(fr|en)\b/)||[])[1];
  if(q)set(q);
  var lang=q||get()||'fr';

  /* ---------- Bouton FR | EN ---------- */
  var css='.lang-sw{display:inline-flex;align-items:center;border:1px solid #dbe4ec;border-radius:999px;overflow:hidden;height:34px;flex:none;font:700 12.5px/1 Mulish,"Segoe UI",system-ui,sans-serif;letter-spacing:.04em;background:#fff}'+
    '.lang-sw button{all:unset;cursor:pointer;padding:0 11px;height:100%;display:flex;align-items:center;color:#0b3a63}'+
    '.lang-sw button[aria-pressed="true"]{background:#0b3a63;color:#fff}'+
    '.lang-sw button:focus-visible{outline:2px solid #4fb54b;outline-offset:-2px}'+
    'header.nav .lang-sw{margin:0 8px}'+
    '#drawer .lang-sw{margin:6px 0 10px;height:38px}'+
    '.lettre-top .lang-sw{margin-left:auto}';
  function sw(){var d=document.createElement('div');d.className='lang-sw';d.setAttribute('role','group');d.setAttribute('aria-label','Langue / Language');
    ['fr','en'].forEach(function(l){var b=document.createElement('button');b.type='button';b.textContent=l.toUpperCase();b.lang=l;
      b.setAttribute('aria-pressed',l===lang?'true':'false');b.title=l==='fr'?'Version française':'English version';
      b.addEventListener('click',function(){if(l===lang)return;set(l);var u=location.href.replace(/([?&])lang=(fr|en)&?/,'$1').replace(/[?&]$/,'');location.replace(u)});d.appendChild(b)});
    d.setAttribute('data-i18n-skip','');return d}
  function mount(){var s=document.createElement('style');s.textContent=css;document.head.appendChild(s);
    var h=document.querySelector('header.nav .wrap'),srch=document.getElementById('open-search');
    if(h){h.insertBefore(sw(),srch&&srch.parentNode===h?srch:h.lastElementChild)}
    var dn=document.getElementById('drawer-nav');if(dn)dn.parentNode.insertBefore(sw(),dn);
    var lt=document.querySelector('[data-lang-slot]');if(lt)lt.appendChild(sw());
    if(!h&&!lt){var f=sw();f.style.cssText='position:fixed;top:10px;right:10px;z-index:60;box-shadow:0 2px 8px rgba(0,0,0,.12)';document.body.appendChild(f)}}

  if(lang!=='en'){document.readyState==='loading'?document.addEventListener('DOMContentLoaded',mount):mount();return}

  /* ---------- Traduction ---------- */
  document.documentElement.lang='en';
  var D=null;
  function h32(s){var h=0x811c9dc5;for(var i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)}return (h>>>0).toString(36)}
  function norm(s){return s.replace(/\s+/g,' ').trim()}
  function tr(s){var n=norm(s);if(!n)return null;var e=D[h32(n)];if(e!=null)return e;return rule(n)}
  function t(n){var e=D[h32(n)];return e!=null?e:(rule(n)||n)}
  function lastParen(s){/* "(…)" final, parenthèses imbriquées comprises */var d=0;for(var i=s.length-1;i>=0;i--){if(s[i]===')')d++;else if(s[i]==='('){d--;if(d===0)return i}}return -1}
  var KIND={'un stage':'an internship','un poste en CDD':'a fixed-term position','un poste en CDI':'a permanent position','un poste avec période d\'essai':'a position with a trial period'};
  function rule(n){var m;
    if(m=n.match(/^Sélectionner (.+)$/))return 'Select '+t(m[1]);
    if(m=n.match(/^Agrandir : (.+)$/))return 'Enlarge: '+t(m[1]);
    if(m=n.match(/^Affiche de l'offre (.+)$/))return 'Job poster: '+t(m[1]);
    if(m=n.match(/^Affiche (.+)$/))return 'Poster: '+t(m[1]);
    if(m=n.match(/^Logo (.+)$/))return m[1]+' logo';
    if(m=n.match(/^(\d+) poste\(s\)$/))return m[1]+' position(s)';
    if(m=n.match(/^(\d+) postes à pourvoir$/))return m[1]+' open positions';
    if(m=n.match(/^dont (\d+) aujourd'hui$/))return 'including '+m[1]+' today';
    if(m=n.match(/^Date limite : (.+)$/))return 'Deadline: '+m[1];
    if(m=n.match(/^Le Cabinet CECFP recrute, pour le compte d'un établissement client, (\d+) personnes? pour (.+?) : (.+)\.$/)){
      var rest=m[3],p=lastParen(rest),title=rest,where='';
      if(p>0&&rest.slice(-1)===')'){title=rest.slice(0,p).trim();where=rest.slice(p+1,-1)}
      var c=where.lastIndexOf(', '),dept=c>0?where.slice(0,c):where,city=c>0?where.slice(c+2):'';
      var num=+m[1];
      return 'On behalf of a client establishment, Cabinet CECFP is recruiting '+num+(num>1?' people':' person')+' for '+(KIND[m[2]]||m[2])+': '+t(title)+(where?' ('+t(dept)+(city?', '+city:'')+')':'')+'.'}
    if(m=n.match(/^(.+) \| Emploi CECFP$/)){var parts=m[1].split(' – ');
      for(var k=parts.length-1;k>0;k--){var left=parts.slice(0,k).join(' – ');if(D[h32(left)]!=null)return D[h32(left)]+' – '+parts.slice(k).join(' – ')+' | CECFP Jobs'}
      return m[1]+' | CECFP Jobs'}
    return null}

  var ATTR=['placeholder','title','alt','aria-label'];
  var SKIP=/^(SCRIPT|STYLE|NOSCRIPT|TEXTAREA|CODE|PRE)$/;
  function node(n){if(n.nodeType===3){var p=n.parentNode;if(!p||SKIP.test(p.nodeName)||p.closest&&p.closest('[data-i18n-skip]'))return;
      var v=n.nodeValue,e=tr(v);if(e!=null&&e!==norm(v)){var lead=v.match(/^\s*/)[0],tail=v.match(/\s*$/)[0];
        if(p.nodeName==='OPTION'&&!p.hasAttribute('value'))p.setAttribute('value',norm(v));
        n.nodeValue=lead+e+tail}return}
    if(n.nodeType!==1||/^(SCRIPT|STYLE|NOSCRIPT)$/.test(n.nodeName)||n.hasAttribute('data-i18n-skip'))return;
    for(var i=0;i<ATTR.length;i++){var a=n.getAttribute(ATTR[i]);if(a){var e2=tr(a);if(e2!=null)n.setAttribute(ATTR[i],e2)}}
    if(n.nodeName==='INPUT'&&/^(submit|button)$/.test(n.type)&&n.value){var e3=tr(n.value);if(e3!=null)n.value=e3}
    if(!SKIP.test(n.nodeName))for(var c=n.firstChild;c;c=c.nextSibling)node(c)}
  function meta(){var e=tr(document.title);if(e!=null&&e!==document.title)document.title=e;
    document.querySelectorAll('meta[name=description],meta[property="og:title"],meta[property="og:description"],meta[name="twitter:title"],meta[name="twitter:description"]').forEach(function(m){var x=tr(m.content||'');if(x!=null)m.content=x});
    var og=document.querySelector('meta[property="og:locale"]');if(og)og.content='en_GB'}
  var busy=false;
  function observe(){new MutationObserver(function(list){if(busy)return;busy=true;
      list.forEach(function(r){if(r.type==='characterData')node(r.target);else if(r.type==='attributes')node(r.target);else r.addedNodes.forEach(node)});
      meta();busy=false}).observe(document.documentElement,{childList:true,subtree:true,characterData:true,attributes:true,attributeFilter:ATTR});
    var tt=document.querySelector('title');if(tt)new MutationObserver(function(){if(!busy){busy=true;meta();busy=false}}).observe(tt,{childList:true,characterData:true,subtree:true})}
  /* masque le français le temps du chargement du dictionnaire (au plus 2,5 s) */
  var hide=document.createElement('style');hide.textContent='body{visibility:hidden}';document.head.appendChild(hide);
  var shown=false;function show(){if(!shown){shown=true;hide.remove()}}
  setTimeout(show,2500);
  function start(){busy=true;node(document.body);meta();busy=false;observe();mount();show()}
  fetch(DICT).then(function(r){return r.json()}).then(function(j){D=j;
    if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start()}).catch(function(){show();mount()});
  window.CECFP_LANG='en';
})();