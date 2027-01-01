import {createRequire} from 'module';import {execSync} from 'child_process';import fs from 'fs';
const {chromium}=createRequire(execSync('npm root -g').toString().trim()+'/')('playwright');
const FPS=30,D=3,L=4,only=process.argv[2];fs.mkdirSync('/tmp/f/fr',{recursive:true});
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const job=async s=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto(`file:///tmp/f/car.html?v=1&s=${s}`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);const n=Math.round((s==8?L:D)*FPS);
 for(let i=0;i<n;i++){if(only&&i!=75)continue;await p.evaluate(t=>ir(t),i/FPS);await p.screenshot({path:`/tmp/f/fr/${s}-${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:92})}await p.close()};
await Promise.all([1,2,3,4,5,6,7,8].map(job));await b.close();console.log('listo');
