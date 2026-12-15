// Run from the repository root with Node.js, @resvg/resvg-js and FFmpeg on PATH.
// Build-time tool only. No model calls. See README.md in this folder.
const fs = require('node:fs')
const os = require('node:os')
const path = require('node:path')
const {spawnSync} = require('node:child_process')
const {Resvg} = require('@resvg/resvg-js')
const W = 1000, H = 476
const mint = '#71e8cf', pale = '#f8fafc', gold = '#ffd074', subtle = '#aec6de'
const escape = s => String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')
const rect = (x,y,w,h,r,c) => '<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+r+'" fill="'+c+'"/>'
function label(x,y,s,size=28,color=pale,bold=0,mono=false) {
  const font = mono ? 'Consolas, DejaVu Sans Mono, monospace' : 'Arial, Microsoft YaHei, Noto Sans CJK SC, sans-serif'
  return '<text x="'+x+'" y="'+y+'" font-family="'+font+'" font-size="'+size+'" font-weight="'+(bold?700:400)+'" fill="'+color+'" xml:space="preserve">'+escape(s)+'</text>'
}
function frame(title, index, top, body, footer) {
  let drawing = rect(0,0,W,H,0,'#101f38') + rect(0,0,W,71,0,'#1c3654')
  for (let i=0;i<3;i++) drawing+=rect(33+i*24,30,13,13,7,['#fa8d76',gold,mint][i])
  drawing+=label(123,46,title,27,pale,1,true)
  for(let i=0;i<3;i++) drawing+=rect(782+65*i,33,54,7,3,i===index?mint:'#45637f')
  drawing+=label(38,119,top,23,subtle,1)+body
  drawing+=rect(38,399,924,2,1,'#2b4965')+label(39,445,footer,23,mint,1)
  drawing+=label(869,445,'0'+(index+1)+' / 03',22,subtle,0,true)
  drawing+=rect(0,H-5,Math.round(W*(index+1)/3),5,0,mint)
  return '<svg xmlns="http://www.w3.org/2000/svg" width="'+W+'" height="'+H+'">'+drawing+'</svg>'
}
function lines(a,x,y,size,dy,colour,bold=0,mono=false) {
  return a.map((s,i)=>label(x,y+i*dy,s,size,colour,bold,mono)).join('')
}
function clip(s,y,h) {
  return '<defs><clipPath id="clip">'+rect(0,y,W,Math.max(0,h),0,'white')+'</clipPath></defs><g clip-path="url(#clip)">'+s+'</g>'
}
function makeGif(name, lengths, draw) {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(),'course-gif-'))
  let last='', previous, elapsed=0
  const fps=10
  // Cache the poses at rest. Each output frame is 100 ms.
  for(let i=0;i<lengths.length;i++) {
    for(let f=0;f<lengths[i];f++) {
      const svg=draw(i, f)
      const filename=path.join(tmp,String(elapsed).padStart(3,'0')+'.png')
      if(svg===last) fs.copyFileSync(previous,filename)
      else {
        const image=new Resvg(svg,{font:{loadSystemFonts:true,defaultFontFamily:'Arial'}}).render()
        fs.writeFileSync(filename,image.asPng())
      }
      last=svg
      previous=filename
      elapsed++
    }
  }
  const result=spawnSync('ffmpeg',['-v','error','-y','-framerate',String(fps),'-i',path.join(tmp,'%03d.png'),
    '-filter_complex','split[s0][s1];[s0]palettegen=stats_mode=full[p];[s1][p]paletteuse=dither=none:diff_mode=rectangle',
    '-loop','0', 'docs/'+name+'.gif'],{stdio:'inherit'})
  if(result.status!==0) throw new Error('FFmpeg failed')
  for (let i=0;i<elapsed;i++) fs.unlinkSync(path.join(tmp,String(i).padStart(3,'0')+'.png'))
  fs.rmdirSync(tmp)
  console.log(name, elapsed/fps+' seconds')
}
const drill=JSON.parse(fs.readFileSync('evals/first-turn.json','utf8'))
const opening=drill.trials.find(t=>t.condition==='skill'&&t.trial===1).reply.split('\n').pop()
const questions=[
  ['Use this practice bank to start a short drill on', 'what I still need to work on. Let\'s begin.'],
  ['What does “pooled” mean here?', 'Don’t give away the method.'],
  ['I got 15 by averaging 10 and 20. Am I right?', 'If not, give me just one hint. Don’t solve it yet.']
]
const replies=[
  ['Two labs have 3 and 7 readings with means 10 and 20','respectively. What is the pooled mean?'],
  ['“Pooled” means combined into one group. The question','asks for the mean of all the readings from both labs','together.'],
  ['Not quite. One hint: Should both labs contribute equally','to the pooled mean if they have different numbers of','readings?']
]
if(questions[0].join(' ')!==drill.prompt||replies[0].join(' ')!==opening)
  throw new Error('Update the English line breaks to match the log.')
for(const a of [1,2]) {
  const guide=fs.readFileSync('README.md','utf8')
  if(!guide.includes(questions[a].join(' '))||!guide.includes(replies[a].join(' ')))
    throw new Error('Check dialogue against the transcript.')
}
const zhQ=[
  ['用这份题库开始一轮短练习，','挑出我还需要练的题。开始吧。'],
  ['这里的 pooled 是什么意思？','先别讲解法。'],
  ['我把 10 和 20 平均了一下，得到 15。','对吗？错了只给一个提示。']
]
const zhR=[replies[0],['Pooled 表示合在一起。题目要你求两个实验室','所有测量值放在一起后的平均数。'],['还差一点。两间实验室的测量次数不同，','算总平均数时，它们应该各占一半吗？']]
function drillScene(zh) {
  return (i,f)=>{
    const q=(zh?zhQ:questions)[i],r=(zh?zhR:replies)[i]
    const top=zh?['学生  /  用自己的题库','学生  /  只问题意','学生  /  尝试作答'][i]:
      ['STUDENT   /   Start a drill','STUDENT   /   Clarify the wording','STUDENT   /   Try an answer'][i]
    let body=lines(q,38,164,30,38,pale,1)
    body+=rect(36,228,928,149,16,'#1d3b55')
    const coach=label(57,267,i===0?'A2':(zh?'提示':'AI'),24,mint,1)+lines(r,147,268,29,40,pale)
    if(f<8) {
      for(let d=0;d<3;d++) body+=rect(60+22*d,259,12,12,6,d===Math.floor(f/2)%3?mint:'#598199')
    } else body+=clip(coach,231,Math.min(146,25*(f-7)))
    return frame('$exam-simulator   /   practice.md',i,top,body,
      zh?['一次一道题，先等学生回答','解释题意，保留解题机会','给一个提示，停下来等下一次尝试'][i]:
      ['One question at a time','Explain the term without solving the problem','One hint, then wait for another attempt'][i])
  }
}
function terminalScene(zh) {
  const args=['demo.py',...(zh?['--lang','zh']:[])]
  const p=spawnSync('python',args,{encoding:'utf8'})
  if(p.status!==0) throw new Error(p.stderr)
  const rows=p.stdout.trim().replaceAll('\r','').split('\n')
  const command='python '+args.join(' ')
  const sections=['01  ','02  ','03  '].map(n=>rows.findIndex(row=>row.startsWith(n)))
  if(sections.includes(-1)||!p.stdout.includes('47.5 s / 45 s')||!p.stdout.includes('5.limit'))
    throw new Error('Review the demo output before rendering.')
  return (i,f)=>{
    const s=sections[i]
    const top=rows[s]
    let body=''
    if(i<2){
      body=lines(rows.slice(s+1,s+3).map(r=>r.trim()),44,204,34,74,pale,0,true)
      body+=rect(32,157,5,53,2,gold)+rect(32,231,5,53,2,mint)
    }else{
      const [duration, over, missing]=rows.slice(s+1,s+4).map(line=>line.trim())
      body+=label(39,179,duration,34,pale,1,true)
      const [used,limit]=duration.match(/[0-9]+(?:\.[0-9]+)?/g).map(Number)
      const bar=Math.round(918*limit/used)
      body+=rect(40,207,918,20,8,gold)+rect(40,207,bar,20,8,mint)
      body+=rect(40+bar-2,198,4,38,2,pale)
      body+=label(39,290,over,33,gold,1,true)
      body+=label(39,350,missing,33,pale,0,true)
    }
    const wait=i===0?14:1
    body=clip(body,135,Math.min(264,(f-wait+1)*40))
    const title='$ '+command.slice(0,i?command.length:Math.ceil(command.length*(f+1)/12))+(f<12&&!i?'_':'')
    return frame(title,i,(!i&&f<13)?'':top,body,
      zh?['覆盖核查   /   标出缺失和待确认的页','提交检查   /   根目录缺少 README.md','汇报排练   /   要给限制条件留出时间'][i]:
      ['Lecture coverage   /   Two pages need a look','Submission audit   /   README.md is in the wrong folder','Rehearsal   /   Leave time for the limitation'][i])
  }
}
for(const zh of [false,true]) {
  const suffix=zh?'-zh':''
  if(!process.argv.includes('--audit-only')) makeGif('practice'+suffix,[60,63,76],drillScene(zh))
  makeGif('audit'+suffix,[43,36,65],terminalScene(zh))
}
