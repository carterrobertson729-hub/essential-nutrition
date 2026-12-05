(function(){
  var el=document.getElementById('map');
  if(!el||!window.L)return;
  var pins=JSON.parse(el.getAttribute('data-pins'));
  var map=L.map(el,{scrollWheelZoom:false});
  L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'}).addTo(map);
  var pts=[];
  pins.forEach(function(p,i){
    var icon=L.divIcon({className:'pin',html:'<span>'+(i+1)+'</span>',iconSize:[34,34],iconAnchor:[17,34],popupAnchor:[0,-30]});
    var m=L.marker([p.lat,p.lng],{icon:icon,title:p.n}).addTo(map);
    var box=document.createElement('div');
    var h=document.createElement('strong');h.textContent=p.n;box.appendChild(h);
    var a=document.createElement('div');a.textContent=p.a;box.appendChild(a);
    var t=document.createElement('a');t.href='tel:'+p.p.replace(/-/g,'');t.textContent=p.p;box.appendChild(t);
    box.appendChild(document.createElement('br'));
    var d=document.createElement('a');d.href=p.d;d.target='_blank';d.rel='noopener';d.textContent='Get directions';box.appendChild(d);
    m.bindPopup(box);
    pts.push([p.lat,p.lng]);
  });
  map.fitBounds(pts,{padding:[50,50]});
  // allow scroll-zoom only after the map is clicked, so the page still scrolls normally
  map.on('click focus',function(){map.scrollWheelZoom.enable();});
  map.on('mouseout',function(){map.scrollWheelZoom.disable();});
})();
