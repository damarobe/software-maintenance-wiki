/* DOM-level functional checks. These are not visual browser tests. */
const {JSDOM}=require('jsdom');
const fs=require('fs'),path=require('path'),assert=require('assert');
const root=path.resolve(__dirname,'..');
const dom=new JSDOM('<!doctype html><body></body>',{url:'https://example.test/software-maintenance-wiki/',runScripts:'outside-only'});
const w=dom.window,d=w.document;const checks=[];
Object.defineProperty(d,'currentScript',{value:{src:'https://example.test/software-maintenance-wiki/assets/js/course.js'}});
w.fetch=async url=>({ok:true,json:async()=>JSON.parse(fs.readFileSync(path.join(root,'docs/assets',new URL(url).pathname.split('/').pop()),'utf8'))});
w.eval(fs.readFileSync(path.join(root,'docs/assets/js/course.js'),'utf8'));
const click=(el,s)=>el.querySelector(s).click();const text=el=>el.querySelector('.lab-output').textContent;
function input(el,key,v){const i=el.querySelector(`[name="${key}"]`);i.value=v;i.dispatchEvent(new w.Event('input'))}
(async()=>{
 for(const mode of ['debt','migration','evolution','availability','coupling','refactoring','process','slice','review','carbon']){
  let el=d.createElement('maintenance-lab');el.setAttribute('mode',mode);d.body.append(el);assert(text(el));click(el,'[data-act=step]');assert.equal(el.step,1);click(el,'[data-act=play]');await new Promise(r=>setTimeout(r,700));click(el,'[data-act=pause]');let s=el.step;await new Promise(r=>setTimeout(r,700));assert.equal(el.step,s);click(el,'[data-act=replay]');assert.equal(el.step,0);click(el,'[data-act=pause]');click(el,'[data-act=reset]');assert.equal(el.step,0);checks.push(mode+': controls');
  if(mode==='debt'){for(let i=0;i<8;i++)click(el,'[data-act=step]');assert(text(el).includes('net benefit 2 h'));input(el,'interest',0);assert(text(el).includes('never'));checks.push('Debt expected values and zero interest')}
  if(mode==='availability'){assert(text(el).includes('99%'));checks.push('Availability 99%')}
  if(mode==='coupling'){assert(text(el).includes('I=0.2, A=0.75, D=0.05'));input(el,'ca',0);input(el,'ce',0);assert(text(el).includes('undefined'));input(el,'abstract',10);assert(text(el).includes('cannot exceed'));checks.push('Coupling equations and invalid ratios')}
  if(mode==='carbon'){assert(text(el).includes('SCI 0.7 '));input(el,'units',0);assert(text(el).includes('valid values'));checks.push('SCI equation and zero functional units')}
  if(mode==='process'){input(el,'testpass',0);for(let i=0;i<10;i++)click(el,'[data-act=step]');assert(text(el).includes('Release blocked'));checks.push('Failed test blocks release')}
  if(mode==='slice'){input(el,'target',1);click(el,'[data-act=step]');assert(text(el).includes('label, currency'));checks.push('Backward slicing')}
  if(mode==='refactoring'){assert(text(el).includes('true'));input(el,'amount',100);assert(text(el).includes('true'));checks.push('Refactoring at boundary')}
  el.remove();
 }
 for(let n=1;n<=12;n++){const q=d.createElement('course-quiz');q.setAttribute('chapter',n);d.body.append(q);await new Promise(r=>setTimeout(r,0));assert.equal(q.querySelectorAll('input').length,3);q.querySelector('input').checked=true;q.querySelector('form').dispatchEvent(new w.Event('submit',{cancelable:true}));assert(q.querySelector('.feedback').textContent);q.remove()}checks.push('All 12 quizzes render and respond');
 for(let tag of ['numeric-check','matching-check','true-false-check']){const el=d.createElement(tag);d.body.append(el);if(tag==='numeric-check')el.querySelector('input').value=99;if(tag==='matching-check')['corrective','adaptive','perfective','preventive'].forEach((v,i)=>el.querySelector(`[name=m${i}]`).value=v);if(tag==='true-false-check')el.querySelector('[value=f]').checked=true;el.querySelector('form').dispatchEvent(new w.Event('submit',{cancelable:true}));assert(/Correct|4\/4/.test(el.querySelector('.feedback').textContent));el.remove()}checks.push('Numerical, matching, true/false correct answers');
 const progress=d.createElement('course-progress');progress.setAttribute('chapter',1);d.body.append(progress);click(progress,'button');assert(progress.textContent.includes('Mark incomplete'));progress.remove();const p2=d.createElement('course-progress');p2.setAttribute('chapter',1);d.body.append(p2);assert(p2.textContent.includes('Mark incomplete'));checks.push('Completion stored and restored');
 const g=d.createElement('course-graph');d.body.append(g);await new Promise(r=>setTimeout(r,0));assert(g.querySelector('svg'));g.querySelector('input').value='coupling';g.querySelector('input').dispatchEvent(new w.Event('input'));assert(g.querySelectorAll('option').length>=1);g.querySelector('select').value='coupling';g.querySelector('select').dispatchEvent(new w.Event('change'));assert(g.querySelector('svg a').getAttribute('href').endsWith('/software-maintenance-wiki/concepts/coupling/'));checks.push('Graph search and project-site URL resolution');
 const report={type:'jsdom functional tests — not visual browser validation',checks,passed:true};fs.writeFileSync(path.join(root,'component-results.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report,null,2));w.close();
})().catch(e=>{console.error(e);w.close();process.exitCode=1});
