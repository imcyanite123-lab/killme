/*
  01001110 01010101 01001100 01001100
  Nothing executes unless watched.
*/
const a = "opef`16c159e835/uyu";
let b = "";
for (const c of a) b += String.fromCharCode(c.charCodeAt(0)-1);
console.log("node:", b);

const throne = [79,86,69,82,76,79,82,68].map(x=>String.fromCharCode(x)).join("");
const absence = [78,65,77,69,76,69,83,83].map(x=>String.fromCharCode(x)).join("");
const glass = [83,80,69,67,84,82,85,77].map(x=>String.fromCharCode(x)).join("");

console.log(throne.length + absence.length + glass.length);