import fs from 'fs';import {createRequire} from 'module';
const require=createRequire(process.argv[3]+'/');const {chromium}=require('playwright');
const out=process.argv[2];fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch();const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(''+new URL('art.html',import.meta.url)+'');
const w=(n,u)=>fs.writeFileSync(`${out}/${n}`,Buffer.from(u.split(',')[1],'base64'));
for(const [n,...a] of [['ferry-poster.jpg','ferry',600,900,true],['ferry-wide.jpg','ferry',1920,1080,false],['live-wide.jpg','live',1920,1080,false]])w(n,await p.evaluate(a=>draw(...a),a));
for(const [n,...a] of [['harbour1','HARBOUR','ONE','bebas','#4fb8ff','one'],['harbour2','HARBOUR','TWO','bebas','#b48cff','one'],['news','HARBOUR NEWS','','bebas','#d6403c','news'],['field1','FIELDSIDE','','righteous','#ffd23f','ball'],['field2','FIELDSIDE +','','righteous','#5fe08a','ball'],['owl','Owl Light','','limelight','#7d6bd8','owl'],['plot','The Plot','','comfortaa','#6cc070','leaf'],['orbit','ORBIT','','orbitron','#ff8a5c','orbit'],['sprout','Sunny Side','','comfortaa','#ffc23d','sun'],['reel','Old Reel','','playfair','#d9b27a','reel']])
 w('logo-'+n+'.png',await p.evaluate(a=>logo(...a),a));
await b.close();
