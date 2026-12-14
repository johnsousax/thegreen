(function(){
  var h=document.querySelector('.hdr');
  function onS(){h&&h.classList.toggle('solid',window.scrollY>40||document.body.classList.contains('inner'))}
  onS();window.addEventListener('scroll',onS,{passive:true});
  var b=document.querySelector('.burger');
  if(b){b.addEventListener('click',function(){document.body.classList.toggle('menu')});
    document.querySelectorAll('.nav a').forEach(function(a){a.addEventListener('click',function(){document.body.classList.remove('menu')})});}
  var els=document.querySelectorAll('.rv');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12,rootMargin:'0px 0px -40px 0px'});
    els.forEach(function(e){io.observe(e)});
  }else{els.forEach(function(e){e.classList.add('in')})}
  var tabs=document.querySelectorAll('.tab');
  tabs.forEach(function(t){t.addEventListener('click',function(){
    var s=document.getElementById(t.dataset.go);if(s)s.scrollIntoView({behavior:'smooth'});
  })});
  var secs=document.querySelectorAll('.menu-sec');
  if(secs.length&&'IntersectionObserver' in window){
    var so=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){tabs.forEach(function(t){t.classList.toggle('on',t.dataset.go===e.target.id)})}})},{rootMargin:'-45% 0px -50% 0px'});
    secs.forEach(function(s){so.observe(s)});
  }
  var y=document.getElementById('ano');if(y)y.textContent=new Date().getFullYear();
})();
