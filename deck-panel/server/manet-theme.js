// Panel colour: read from the server, follow changes made on any screen. COLOR buttons call manetColor().
const MANET_THEMES=['green','amber','red','day'];
function manetApply(n){if(!MANET_THEMES.includes(n))return;document.body.classList.remove(...MANET_THEMES);document.body.classList.add(n);window.manetTheme=n}
async function manetPoll(){try{manetApply((await (await fetch('/theme',{cache:'no-store'})).json()).name)}catch(e){}}
async function manetColor(){const n=MANET_THEMES[(MANET_THEMES.indexOf(window.manetTheme)+1)%MANET_THEMES.length];manetApply(n);try{await fetch('/theme/'+n,{method:'POST'})}catch(e){}}
manetPoll();setInterval(manetPoll,3000);
