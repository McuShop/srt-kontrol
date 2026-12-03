export function validate(input) {
  const errors = [];
  const text = input.replace(/\r\n?/g, "\n").trim();
  const add = (block, code, message) => errors.push({block, code, message});
  if (!text) { add(0,"empty","Dosya boş."); return {count:0,errors}; }
  const blocks = text.split(/\n[ \t]*\n(?:[ \t]*\n)*/);
  const stamp = "([0-9]{2,}):([0-5][0-9]):([0-5][0-9]),([0-9]{3})";
  const timing = new RegExp("^"+stamp+"\\s+-->\\s+"+stamp+"$");
  const ms = (v) => ((Number(v[0])*60+Number(v[1]))*60+Number(v[2]))*1000+Number(v[3]);
  let previousEnd = -1;
  blocks.forEach((block,i) => {
    const n=i+1, lines=block.split("\n");
    if(lines[0].trim()!==String(n)) add(n,"sequence",`Sıra numarası ${n} olmalı.`);
    const match=timing.exec((lines[1]||"").trim());
    const start=match?ms(match.slice(1,5)):NaN, end=match?ms(match.slice(5,9)):NaN;
    if(!Number.isSafeInteger(start)||!Number.isSafeInteger(end)) add(n,"timestamp","Geçersiz zaman kodu.");
    else if(end<=start) add(n,"interval","Bitiş başlangıçtan sonra olmalı.");
    else {
      if(start<previousEnd) add(n,"overlap","Önceki altyazıyla çakışma veya zaman sırası hatası.");
      previousEnd=Math.max(previousEnd,end);
    }
    if(!lines.slice(2).some(line=>line.trim())) add(n,"caption","Altyazı metni yok.");
  });
  return {count:blocks.length,errors};
}
