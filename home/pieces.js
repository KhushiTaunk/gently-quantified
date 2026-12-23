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
  { id:"story", title:"The story of my weeks",
    count:6, unit:"chapters", color:"#D9503F",
    img:"img/story.webp", w:760, h:399, href:"https://khushitaunk.github.io/gently-quantified/" },

  { id:"shelf", title:"Shelf Aware",
    count:25, unit:"books", color:"#8A6FE0",
    img:"img/shelf.webp", w:760, h:506, href:"https://khushitaunk.github.io/gently-quantified/shelf-aware/" },

  { id:"desks", title:"My Other Desks",
    count:11, unit:"cafes", color:"#B9834E",
    img:"img/desks.webp", w:760, h:475, soon:true },

  { id:"wardrobe", title:"I have nothing to wear",
    count:180, unit:"pieces", color:"#E0B92E",
    strands:[["never worn",24],["rarely",70],["now and then",44],["regulars",42]],
    img:"img/wardrobe.webp", w:800, h:710, href:"https://khushitaunk.github.io/gently-quantified/nothing-to-wear/" },

  { id:"gift", title:"Santa's Pipeline",
    count:7, unit:"toys", color:"#2F8F5B",
    img:"img/gift.webp", w:640, h:335, href:"https://khushitaunk.github.io/gently-quantified/santas-pipeline/" },

  { id:"notebook", title:"A peek into my notebook",
    color:"#EE7C8A", notebook:true,
    img:"img/notebook-photo.webp", w:758, h:760, href:"#notebook" }
];

window.NOTEBOOK = [
  { title:"The weekly pages", meta:"May 2025 to Sep 2026 · 17 pages", img:"img/notebook-photo.webp", w:758, h:760,
    href:"https://khushitaunk.github.io/gently-quantified/sketches.html" },
  { title:"October, as a roller coaster", meta:"Oct 2026 · The Ride and the Rumble", img:"img/october.webp", w:760, h:234 },
  { title:"November, as a board game", meta:"Nov 2026 · four sketches", img:"img/november.webp", w:760, h:542 },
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
