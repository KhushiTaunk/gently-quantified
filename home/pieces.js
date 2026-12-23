/* ------------------------------------------------------------------
   Everything the home page shows comes from this file.

   PIECES    the gallery (the pin board and the cords
             read this list). To add a data story, copy one block.
   NOTEBOOK  what opens when someone clicks "my notebook": the
             hand-drawn pages and one entry for every month's story.
             To add a new month, copy one block here and one line
             in WEEKS below.
   WEEKS     one line per notebook drawing: the month it belongs to
             and how many weeks it covers. full = whole weeks,
             part = a stretch shorter than a week. A month counts
             as 4 weeks. The knotted cords are drawn from this.
------------------------------------------------------------------- */
window.SITE = "https://khushitaunk.com";

window.PIECES = [
  { id:"story", title:"The story of my weeks", kind:"Scroll story", year:"2026",
    count:6, unit:"chapters", color:"#D9503F",
    line:"From checkboxes to roller coasters, told as you scroll.",
    img:"img/story.jpg", href:"https://khushitaunk.github.io/gently-quantified/" },

  { id:"shelf", title:"Shelf Aware", kind:"Walk-through library", year:"2026",
    count:25, unit:"books", color:"#8A6FE0",
    line:"Every book, shelved by the feelings it left behind.",
    img:"img/shelf.jpg", href:"https://khushitaunk.github.io/gently-quantified/shelf-aware/" },

  { id:"desks", title:"My Other Desks", kind:"Map", year:"2026",
    count:11, unit:"cafes", color:"#B9834E",
    line:"The cafes I work from, mapped from my front door.",
    img:"img/desks.jpg", href:"https://khushitaunk.github.io/gently-quantified/my-other-desks/" },

  { id:"wardrobe", title:"I have nothing to wear", kind:"Painted, drawn, sorted", year:"2026",
    count:180, unit:"pieces", color:"#E0B92E",
    strands:[["never worn",24],["rarely",70],["now and then",44],["regulars",42]],
    line:"I said it so often, I decided to prove it.",
    img:"img/wardrobe.jpg", soon:true },

  { id:"gift", title:"Santa's Pipeline", kind:"Playable gift", year:"2026",
    count:7, unit:"toys", color:"#2F8F5B",
    line:"Seven gifts. Each one opens into a chart you can play.",
    img:"img/gift.jpg", href:"https://khushitaunk.github.io/gently-quantified/santas-pipeline/" },

  { id:"notebook", title:"A peek into my notebook", kind:"Drawn by hand", year:"2025 to 2026",
    color:"#EE7C8A", notebook:true,
    line:"Every week and every month, drawn a new way.",
    img:"img/notebook-photo.jpg", href:"#notebook" }
];

window.NOTEBOOK = [
  { title:"The weekly pages", meta:"May 2025 to Sep 2026 · 17 pages", img:"img/notebook-photo.jpg",
    href:"https://khushitaunk.github.io/gently-quantified/sketches.html" },
  { title:"October, as a roller coaster", meta:"Oct 2026 · The Ride and the Rumble", img:"img/october.jpg" },
  { title:"November, as a board game", meta:"Nov 2026 · four sketches", img:"img/november.jpg" },
  { title:"December", meta:"still being drawn", img:"", href:"" }
];

/* month, name, whole weeks, part weeks */
window.WEEKS = [
  ["2025-05","Week one, in boxes",1,0],
  ["2025-06","Checkboxes",2,0],
  ["2025-06","Little pyramids",2,1],
  ["2025-07","A garden of attempts",2,0],
  ["2025-07","A week in circles",1,0],
  ["2025-09","The abacus",1,0],
  ["2025-09","The rhythm of my week",1,0],
  ["2025-10","Faces of my week",1,0],
  ["2025-10","The chemistry of my week",1,0],
  ["2025-11","DNA of days",2,1],
  ["2026-01","A sky full of kites",0,1],
  ["2026-01","Jenga of my week",1,0],
  ["2026-03","The March hive",4,0],
  ["2026-08","Seven little suns",1,0],
  ["2026-08","The week work gave back",1,0],
  ["2026-09","From confusion to clarity",1,0],
  ["2026-10","The ride and the rumble",4,0],
  ["2026-11","November",4,0]
];
window.SPAN = ["2025-05","2026-12"];
