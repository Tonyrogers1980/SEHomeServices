// Live Google rating and reviews (edge function google-reviews). The dated text stays if Google can't be reached, so there is never a gap.
(()=>{const C=document.querySelector('#gc');if(!C)return;const e=s=>String(s??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';'),u=s=>/^https:\/\//.test(s||'')?e(s):'#';
const go=async()=>{try{const d=await (await fetch('https://uetdrzzgydintdscvckn.supabase.co/functions/v1/google-reviews'+(window.gcPlain?'':'?reviews=1'))).json();if(!d.ok)return;
const r=(+d.rating).toFixed(1),st=(n,c)=>`<i class="st ${c}" role="img" aria-label="${n} out of 5 stars" style="--p:${n/5*100}%"></i>`;
if(window.gcPlain)d.reviews=[];C.classList.add(d.reviews.length?'live':'rated');C.querySelector('.gc-n').textContent=r;C.querySelector('.gc-s').innerHTML=st(r,'')+`<span>${+d.count} reviews</span>`;
C.querySelector('.gc-l').hidden=false;if(d.reviews.length){const L=C.querySelector('.gc-r');L.hidden=false;L.innerHTML=d.reviews.map(v=>`<li><a class="gc-w" href="${u(v.profile)}" target="_blank" rel="noopener"><img src="${u(v.photo)}" alt="" width="44" height="44" loading="lazy" referrerpolicy="no-referrer"><span><b>${e(v.name)}</b><small>${e(v.when)}</small></span></a>${st(+v.stars,'s')}<p>${e(v.text)}</p><a class="m" href="${u(v.url)}" target="_blank" rel="noopener">Read on Google Maps</a></li>`).join('');C.querySelector('.gc-f small').hidden=false}
if(/^https:\/\//.test(d.url))C.querySelector('.gc-f a').href=d.url}catch{}};
new IntersectionObserver((x,o)=>{if(x[0].isIntersecting){o.disconnect();go()}},{rootMargin:'250px'}).observe(C)})();
