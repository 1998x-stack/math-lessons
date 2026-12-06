"use strict";
// Structural contract checks. Deliberately not a mathematical/pedagogical proof.
function inspect(story, html=null, options={}) {
  const issues=[], seen=new Set(), questions=new Set();
  if(!story || typeof story.title!=="string" || !story.title.trim() || !Array.isArray(story.slides) || !story.slides.length) return ["invalid storyboard"];
  const fields=["id","title","goal","entry","question","visual","exit","teacher"];
  for(const [i,s] of story.slides.entries()){
    const tag="slide "+(i+1);
    if(!s || typeof s!=="object"){issues.push(tag+": invalid object");continue}
    for(const k of fields)if(typeof s[k]!=="string"||!s[k].trim())issues.push(tag+": missing "+k);
    if(seen.has(s.id))issues.push(tag+": duplicate id");
    if(!Array.isArray(s.dependencies))issues.push(tag+": missing dependencies");
    else {
      if(new Set(s.dependencies).size!==s.dependencies.length)issues.push(tag+": duplicate dependency");
      for(const d of s.dependencies)if(!seen.has(d))issues.push(tag+": dependency is not an earlier slide: "+d);
    }
    if(!Array.isArray(s.reveal)||!s.reveal.length||s.reveal.some(x=>typeof x!=="string"||!x.trim()))issues.push(tag+": empty reveal");
    if(typeof s.question==="string"){
      const q=s.question.trim();
      if(questions.has(q))issues.push(tag+": repeated question (review or differentiate the task)");
      questions.add(q);
    }
    for(const k of ["misconception","successCriterion"])if(story.version==="2.5"&&(typeof s[k]!=="string"||!s[k].trim()))issues.push(tag+": missing "+k);
    if(s.visualMode!==undefined&&!["exact","schematic"].includes(s.visualMode))issues.push(tag+": invalid visualMode");
    seen.add(s.id);
  }
  if(options.newDeck && story.slides.at(-1)?.role!=="practice")issues.push("new deck must end with role=practice");
  if(html!==null){
    let titles=[...html.matchAll(/<section\b[^>]*\bdata-title=["']([^"']+)["']/gi)].map(m=>m[1]);
    // Math Sprint dynamic decks contain a frozen JSON lesson object and known renderer.
    if(!titles.length&&story.renderer==="math-sprint-v29"){
      const match=html.match(/(?:^|<script>)const lesson=(\{.*\});$/m);
      try{const d=JSON.parse(match?.[1]||"null");if(!d||!Array.isArray(d.slides)||!html.includes("section.dataset.role=i===lesson.slides.length-1?'practice':'lesson'")||!html.includes("section.dataset.opening=i===0"))throw Error("renderer contract");
      titles=d.slides.map(s=>s.title);if(d.slides.at(-1)?.visual!=="practice")issues.push("runtime practice manifest missing");
      }catch(e){issues.push("invalid dynamic manifest: "+e.message)}
    }
    if(!titles.length&&story.renderer==="vector-extrema-v29"){
      try{const match=html.match(/const slidesData=(\[.*?\]);\s*const richData=/s);const d=JSON.parse(match?.[1]||"null");
        if(!Array.isArray(d)||!html.includes("sec.dataset.role=s.role")||!html.includes("sec.dataset.opening=String(i===0)")||!html.includes("vis.dataset.openingScene='true'")||d.at(-1)?.role!=="practice")throw Error("renderer contract");
        const o=story.opening;if(!o||o.visualRequired!==true||o.answerHidden!==true||!o.objects?.length||!o.relations?.length||!o.target||!o.reason)throw Error("opening contract");
        titles=d.map(s=>s.title);
      }catch(e){issues.push("invalid vector dynamic manifest: "+e.message)}
    }
    if(titles.length!==story.slides.length)issues.push("static HTML slide count differs: "+titles.length+" vs "+story.slides.length);
    else titles.forEach((t,i)=>{if(t!==story.slides[i]?.title)issues.push("static HTML title mismatch at slide "+(i+1))});
  }
  return issues;
}
if(typeof module==="object")module.exports={inspect};
if(typeof require==="function"&&require.main===module){
  const fs=require("node:fs");
  const args=process.argv.slice(2), newDeck=args.includes('--new-deck');
  const [file,html]=args.filter(a=>a!=='--new-deck');
  if(!file){console.error("Usage: node scripts/check_storyboard.cjs storyboard.json [static-deck.html] [--new-deck]");process.exit(2)}
  const errors=inspect(JSON.parse(fs.readFileSync(file,"utf8")),html?fs.readFileSync(html,"utf8"):null,{newDeck});
  if(errors.length){console.error(errors.join("\n"));process.exit(1)}
  console.log("Storyboard structure passed (not a mathematical or visual review).");
}
