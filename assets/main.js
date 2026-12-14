(function(){
  var b=document.body,h=document.querySelector('.hdr');
  function onS(){h&&h.classList.toggle('solid',window.scrollY>40||b.classList.contains('inner'))}
  onS();window.addEventListener('scroll',onS,{passive:true});

  /* menu do celular */
  var burger=document.querySelector('.burger');
  function menu(open){b.classList.toggle('menu',open);if(burger)burger.setAttribute('aria-expanded',open?'true':'false')}
  if(burger)burger.addEventListener('click',function(){menu(true)});
  var cl=document.querySelector('.drawer .close');if(cl)cl.addEventListener('click',function(){menu(false)});
  document.querySelectorAll('.drawer a').forEach(function(a){a.addEventListener('click',function(){menu(false)})});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')menu(false)});
  window.addEventListener('resize',function(){if(window.innerWidth>900)menu(false)});

  /* animações de entrada */
  var els=document.querySelectorAll('.rv');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.08,rootMargin:'0px 0px -30px 0px'});
    els.forEach(function(e){io.observe(e)});
  }else{els.forEach(function(e){e.classList.add('in')})}

  /* abas do cardápio */
  var tabs=document.querySelectorAll('.tab');
  tabs.forEach(function(t){t.addEventListener('click',function(){
    var s=document.getElementById(t.dataset.go);if(s)s.scrollIntoView({behavior:'smooth'});
  })});
  var secs=document.querySelectorAll('.menu-sec');
  if(secs.length&&'IntersectionObserver' in window){
    var so=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){tabs.forEach(function(t){t.classList.toggle('on',t.dataset.go===e.target.id)})}})},{rootMargin:'-40% 0px -55% 0px'});
    secs.forEach(function(s){so.observe(s)});
  }
  var y=document.getElementById('ano');if(y)y.textContent=new Date().getFullYear();
})();
