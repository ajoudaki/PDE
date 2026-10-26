// Run in Codex's JavaScript tool orchestration environment, with tools available.
// This transports transcript pages through the command tool without printing
// their contents into model context. Use a fresh export run for reproduction.
function sha256Text(input){
 const bytes=[]; for(const c of input){const n=c.codePointAt(0);if(n<128)bytes.push(n);else if(n<2048)bytes.push(192|(n>>6),128|(n&63));else if(n<65536)bytes.push(224|(n>>12),128|((n>>6)&63),128|(n&63));else bytes.push(240|(n>>18),128|((n>>12)&63),128|((n>>6)&63),128|(n&63));}
 const len=bytes.length;const bitlen=len*8;bytes.push(128);while(bytes.length%64!==56)bytes.push(0);for(let j=7;j>=0;j--)bytes.push(Math.floor(bitlen/2**(j*8))&255);
 const k=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
 const h=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];const rr=(x,n)=>(x>>>n)|(x<<(32-n));
 for(let off=0;off<bytes.length;off+=64){const w=[];for(let j=0;j<16;j++)w[j]=(bytes[off+4*j]<<24)|(bytes[off+4*j+1]<<16)|(bytes[off+4*j+2]<<8)|bytes[off+4*j+3];for(let j=16;j<64;j++){const a=w[j-15],b=w[j-2];w[j]=(w[j-16]+(rr(a,7)^rr(a,18)^(a>>>3))+w[j-7]+(rr(b,17)^rr(b,19)^(b>>>10)))|0;}let [a,b,c,d,e,f,g,q]=h;for(let j=0;j<64;j++){const t1=(q+(rr(e,6)^rr(e,11)^rr(e,25))+((e&f)^((~e)&g))+k[j]+w[j])|0;const t2=((rr(a,2)^rr(a,13)^rr(a,22))+((a&b)^(a&c)^(b&c)))|0;q=g;g=f;f=e;e=(d+t1)|0;d=c;c=b;b=a;a=(t1+t2)|0;}const v=[a,b,c,d,e,f,g,q];for(let j=0;j<8;j++)h[j]=(h[j]+v[j])|0;}
 return {bytes:len,sha256:h.map(n=>(n>>>0).toString(16).padStart(8,"0")).join("")};
}
if (sha256Text("abc").sha256 !== "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad") throw new Error("SHA-256 self-test failed");
const directory = "data/generated/life_skill_candidate_audit_20261025/export_original_ten_20261025_01";
const quote = s => "'" + s.replace(/'/g, "'\\''") + "'";
const countResult = await tools.exec_command({cmd:"python -c " + quote("import json; from pathlib import Path; print(len(json.loads(Path('" + directory + "/page_manifest.json').read_text())))"),max_output_tokens:100});
const count = Number(countResult.output.trim());
const receipts = [];
for (let start = 0; start < count; start += 16) {
  const starts = []; for(let p=start;p<Math.min(count,start+16);p+=2) starts.push(p);
  const results = await Promise.allSettled(starts.map(async p => {
    const r = await tools.exec_command({cmd:"python studies/life_skill_candidate_audit_20261025/transfer_export_pages.py " + directory + " " + p + " --count 2",max_output_tokens:20000,yield_time_ms:1000});
    if(r.exit_code!==0) throw new Error("Transport command incomplete");
    const pages=JSON.parse(r.output);
    if(pages.length!==Math.min(2,count-p)) throw new Error("Page batch incomplete");
    return pages.map(page=>{
      const actual=sha256Text(page.text);
      if(actual.bytes!==page.bytes || actual.sha256!==page.sha256) throw new Error("Page mismatch");
      return {sample:page.sample,page:page.page,bytes:page.bytes,sha256:page.sha256};
    });
  }));
  for(const r of results) { if(r.status!=="fulfilled") throw r.reason; receipts.push(...r.value); }
}
const receiptPath=directory + "/transfer_receipts.jsonl";
const create=await tools.exec_command({cmd:"python -c " + quote("from pathlib import Path; Path(" + JSON.stringify(receiptPath) + ").open('x').close()"),max_output_tokens:100});
if(create.exit_code!==0) throw new Error("Receipt file already exists");
const lines=receipts.map(r=>JSON.stringify(r)).join("\n")+"\n";
for(let offset=0;offset<lines.length;offset+=14000){
  const code="from pathlib import Path; Path("+JSON.stringify(receiptPath)+").open('a').write("+JSON.stringify(lines.slice(offset,offset+14000))+")";
  const r=await tools.exec_command({cmd:"python -c "+quote(code),max_output_tokens:100});
  if(r.exit_code!==0) throw new Error("Receipt write failed");
}
text({pages_verified:receipts.length,transcript_text_returned_to_model:false});

