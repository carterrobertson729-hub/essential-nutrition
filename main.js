(function(){
  var b=document.getElementById('menuBtn'),n=document.getElementById('nav');
  if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)});}
  // open / closed pill (Central Time)
  try{
    var p=new Intl.DateTimeFormat('en-US',{timeZone:'America/Chicago',weekday:'short',hour:'numeric',minute:'numeric',hour12:false}).formatToParts(new Date()),g={};
    p.forEach(function(x){g[x.type]=x.value});
    var h=(+g.hour%24)+(+g.minute)/60,d=g.weekday;
    document.querySelectorAll('.loc').forEach(function(el){
      var o=JSON.parse(el.getAttribute('data-open')),k=d==='Sun'?'sun':d==='Sat'?'sat':'wk',r=o[k],pill=el.querySelector('.open-pill');
      if(!pill)return;
      var open=r&&h>=r[0]&&h<r[1];
      pill.dataset.state=open?'open':'closed';pill.textContent=open?'Open now':'Closed now';
    });
  }catch(e){}
  // flavor filters
  var q=document.getElementById('q');
  if(q){
    var cat='all',items=[].slice.call(document.querySelectorAll('.flcol li')),cols=[].slice.call(document.querySelectorAll('.flcol'));
    var post=document.getElementById('postOnly'),nopb=document.getElementById('nopb'),none=document.getElementById('none');
    function run(){
      var t=q.value.trim().toLowerCase(),shown=0;
      cols.forEach(function(c){
        var cshow=(cat==='all'||c.dataset.cat===cat),cn=0;
        c.querySelectorAll('li').forEach(function(li){
          var ok=cshow&&(!t||li.dataset.name.indexOf(t)>-1)&&(!post.checked||li.dataset.post==='1')&&(!nopb.checked||li.dataset.pb==='0');
          li.hidden=!ok;if(ok)cn++;
        });
        c.hidden=!cn;shown+=cn;
      });
      none.hidden=shown>0;
    }
    q.addEventListener('input',run);post.addEventListener('change',run);nopb.addEventListener('change',run);
    document.querySelectorAll('.chip').forEach(function(ch){ch.addEventListener('click',function(){
      document.querySelectorAll('.chip').forEach(function(x){x.classList.remove('on')});ch.classList.add('on');cat=ch.dataset.cat;run();});});
  }
  // location map tabs (Google embed)
  var tabs=document.querySelectorAll('.maptab'),fr=document.getElementById('gmap');
  tabs.forEach(function(t){t.addEventListener('click',function(){
    tabs.forEach(function(x){x.classList.remove('on')});t.classList.add('on');
    fr.src='https://www.google.com/maps?q='+t.dataset.q+'&output=embed';fr.title='Map to '+t.dataset.name;
  });});
})();
