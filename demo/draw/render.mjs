import fs from 'fs';import {createRequire} from 'module';
const require=createRequire(process.argv[3]+'/');const {chromium}=require('playwright');
const out=process.argv[2];fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch();const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(''+new URL('art.html',import.meta.url)+'');
const save=async(n,...a)=>fs.writeFileSync(`${out}/${n}.jpg`,Buffer.from((await p.evaluate(a=>draw(...a),a)).split(',')[1],'base64'));
for(const id of await p.evaluate(()=>IDS)){if(!/^hm\d/.test(id))await save(id+'-poster',id,600,900,true);await save(id+'-wide',id,1920,1080,false)}
await save('hollowmere-card','hollowmere',1920,1080,'card');await b.close();
