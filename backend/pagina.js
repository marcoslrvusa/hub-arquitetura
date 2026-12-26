(function(){
var $=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var lado=document.getElementById('lado'),lista=document.getElementById('indice'),busca=document.getElementById('busca'),res=document.getElementById('res');
var secs=$('main section[id]'),links=[];
secs.forEach(function(s){
  if(s.dataset.grupo){var g=document.createElement('li');g.className='grupo';g.textContent=s.dataset.grupo;lista.appendChild(g)}
  var li=document.createElement('li'),a=document.createElement('a');a.href='#'+s.id;a.textContent=s.dataset.nome||s.querySelector('h2').textContent;li.appendChild(a);lista.appendChild(li);links.push({s:s,a:a,li:li});
});
document.getElementById('abre').onclick=function(){var on=lado.classList.toggle('on');this.setAttribute('aria-expanded',on);this.textContent=on?'Fechar':'Índice'};
lista.addEventListener('click',function(e){if(e.target.closest('a')&&lado.classList.contains('on'))document.getElementById('abre').click()});
var obs=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){links.forEach(function(l){l.a.classList.toggle('aqui',l.s===x.target)})}})},{rootMargin:'-90px 0px -70% 0px'});
secs.forEach(function(s){obs.observe(s)});
var plano=function(t){return t.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase()};
var textos=secs.map(function(s){return plano(s.textContent)});
busca.addEventListener('input',function(){
  var q=plano(busca.value.trim()),n=0;
  $('mark').forEach(function(m){m.replaceWith(document.createTextNode(m.textContent))});
  secs.forEach(function(s,i){var ok=!q||textos[i].indexOf(q)>-1;links[i].li.hidden=!ok;s.hidden=!ok;if(ok&&q)n++;s.normalize()});
  $('.grupo',lista).forEach(function(g){var x=g.nextElementSibling,ok=false;while(x&&!x.classList.contains('grupo')){if(!x.hidden)ok=true;x=x.nextElementSibling}g.hidden=!ok});
  res.textContent=q?(n?n+(n>1?' capítulos falam disso':' capítulo fala disso'):'Nada com esse termo'):'';
  if(q.length>2)secs.forEach(function(s){if(!s.hidden)marca(s,q)});
});
function marca(raiz,q){var w=document.createTreeWalker(raiz,NodeFilter.SHOW_TEXT),nos=[],x;while(x=w.nextNode())nos.push(x);
  nos.forEach(function(no){if(no.parentNode.closest('svg,button'))return;var t=no.nodeValue,p=plano(t);if(p.length!==t.length)return;var i=p.indexOf(q);if(i<0)return;
    var f=document.createDocumentFragment(),c=0;while(i>-1){f.appendChild(document.createTextNode(t.slice(c,i)));var m=document.createElement('mark');m.textContent=t.slice(i,i+q.length);f.appendChild(m);c=i+q.length;i=p.indexOf(q,c)}
    f.appendChild(document.createTextNode(t.slice(c)));var d=no.parentNode.closest('details');if(d)d.open=true;no.replaceWith(f)})}
$('pre').forEach(function(p){var b=document.createElement('button');b.type='button';b.textContent='Copiar';b.onclick=function(){navigator.clipboard.writeText(p.querySelector('code').textContent).then(function(){b.textContent='Copiado';setTimeout(function(){b.textContent='Copiar'},1500)})};p.appendChild(b)});
$('.filtro').forEach(function(f){f.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;$('button',f).forEach(function(x){x.setAttribute('aria-pressed',x===b)});var v=b.dataset.v;$('#'+f.dataset.alvo+' [data-e]').forEach(function(r){r.hidden=v&&r.dataset.e.split(' ').indexOf(v)<0})})});
if(location.hash){var alvo=document.getElementById(location.hash.slice(1));if(alvo){var d=alvo.closest('details');if(d)d.open=true;setTimeout(function(){alvo.scrollIntoView()},60)}}
})();
