# פרומפטים ל־Nano Banana – הדמיות פנים

## איך להשתמש
1. בכל פעם מעלים ל־Nano Banana את תמונת הייחוס של המבט (הקובץ `render_*.png` שמופיע ליד הפרומפט).
2. מדביקים את **הבלוק המשותף** ואחריו את **הפרומפט של המבט**.
3. אם הדגם משנה את הגיאומטריה (קיר שנעלם, קשת שזזה), מוסיפים משפט תיקון: *"Keep the exact room layout, wall positions, arch and stair from the reference image. Only add materials, furniture, lighting and realism."*
4. כדאי ליצור 3–4 וריאציות לכל מבט ולבחור. את הסגנון (חומרים וצבעים) אפשר להחליף בבלוק המשותף, ואז כל המבטים יישארו עקביים.

---

## בלוק משותף (להדביק לפני כל מבט)

```
Photorealistic interior architectural photograph of a modern Israeli two-storey semi-detached house, ground floor, open-plan living/kitchen/dining. Use the attached reference image as an exact geometric guide: keep the walls, openings, arch, staircase, windows and furniture positions exactly where they are, and the same camera position and lens. Replace the flat gray 3D-model look with real materials and furnishings.

Style: warm Scandinavian-Mediterranean minimalism. Light natural oak plank flooring (wide planks, matte). Smooth white walls and ceiling, subtle recessed LED downlights plus warm pendant lights over the island and dining table. Natural daylight streaming through large windows and sliding glass doors, soft shadows, gentle reflections on glass, slight film grain. Shot at eye level (about 1.6 m) with a 24 mm full-frame lens, straight verticals, high dynamic range, sharp, 8K, professional architectural photography (Architectural Digest style). Lived-in but tidy: a few books, a bowl of fruit, a throw blanket, indoor plants (olive tree, monstera), a rug.

Materials palette: oak (floor, stair treads, wood feature wall), white matte plaster, off-white quartz countertops with soft veining, matte light-greige kitchen cabinets with slim handles, black metal accents (window frames, stool legs, stair railing), linen and boucle upholstery in cream and warm gray.

Do not add text, people, watermarks or extra walls. Do not change the room layout.
```

---

## 1. מהכניסה לכיוון חדר המדרגות
תמונת ייחוס: `render_entrance_to_stairs.png`

![render_entrance_to_stairs.png](render_entrance_to_stairs.png)

```
Camera: standing just inside the front door, looking diagonally toward the staircase area. 
Left: a kitchen with a long white quartz island and four black metal bar stools, large window in the far wall above the sink with a garden view. 
Center: a closed white plaster wall enclosing the stair room, and beside it the open lower flight of seven wide oak stair treads rising to the left with a slim black metal handrail. 
Right of the stairs: a tall rounded arch (about 1 m wide) opening into a short corridor; through the arch a wooden storage door is visible. 
Far right: the living room with a wood-paneled feature wall (built-in bookshelf and fireplace) and the edge of a gray boucle L-shaped sofa. 
Warm, welcoming entrance mood, daylight from the right side.
```

## 2. מהסלון – לכיוון המדרגות והמטבח
תמונת ייחוס: `render_living_to_arch.png`

![render_living_to_arch.png](render_living_to_arch.png)

```
Camera: standing in the north-east corner of the living room at eye level, looking diagonally across the open space toward the south-west. 
Foreground: a cream boucle L-shaped sofa with cushions, a low oak coffee table with books and a ceramic vase, a soft wool rug. 
Middle ground: a large plain white wall (the corridor wall) on the right; the oak dining table with six upholstered chairs on the left under a modern pendant lamp. 
Background: the kitchen island with bar stools, an oak staircase rising beside a white wall with a thin black railing, and a big window with greenery outside. 
Bright, airy, family living atmosphere.
```

## 3. מהסלון – לכיוון פינת האוכל והכניסה
תמונת ייחוס: `render_living_to_dining.png`

![render_living_to_dining.png](render_living_to_dining.png)

```
Camera: standing near the east side of the living room next to the floor-to-ceiling sliding glass doors (left side of the frame, showing the garden and a wooden deck outside), looking south-west toward the dining area and the entrance. 
Center: the oak dining table with six chairs and a built-in oak bench along the south wall beneath a horizontal window with soft sheer curtains. 
Far right: the kitchen island with stools and the oak staircase beside a white wall. 
Foreground right: the gray/cream sofa and coffee table corner. 
Sunlight patches on the floor, calm and spacious.
```

## 4. מהמטבח – לכיוון החלון
תמונת ייחוס: `render_kitchen_to_window.png`

![render_kitchen_to_window.png](render_kitchen_to_window.png)

```
Camera: standing in the kitchen at its east end, looking west along the length of the room. 
Right: the long white quartz island (about 2.6 m) with a waterfall edge, three or four black bar stools, fruit bowl and a cutting board. 
Left: a run of light-greige cabinets with a stainless steel sink under a large 2.4 m window overlooking the garden, a black gooseneck faucet, herbs on the sill, a dishwasher integrated into the cabinetry. 
Left foreground: a tall white wall; ceiling with recessed downlights and two glass pendants over the island. 
Clean, bright, cooking-ready kitchen, subtle reflections on the countertops.
```

## 5. מהמטבח – לכיוון הסלון
תמונת ייחוס: `render_kitchen_to_living.png`

![render_kitchen_to_living.png](render_kitchen_to_living.png)

```
Camera: standing at the east edge of the kitchen, looking east across the open-plan space. 
Foreground right: the end of the kitchen with tall built-in appliance columns (fridge, pantry, ovens) in matte graphite. 
Middle: the oak dining table with chairs and a built-in oak bench behind it; two tall sliding glass doors showing the garden and deck. 
Left: the wood-paneled feature wall with a built-in bookshelf and a modern fireplace, and the sofa below it. 
Warm afternoon light, long soft shadows on the oak floor.
```

## 6. מפינת האוכל – לכיוון המטבח והמדרגות
תמונת ייחוס: `render_dining_to_kitchen.png`

![render_dining_to_kitchen.png](render_dining_to_kitchen.png)

```
Camera: seated-standing viewpoint at the head of the dining table (table partially visible with plates, glasses, a vase of flowers), looking west. 
Center: the open kitchen with the white island and black stools, the large window beyond it. 
Right: the white corridor wall with the rounded arch and a wooden door visible inside, and the oak staircase rising next to it. 
Left: a white pier wall at the entrance. 
Evening ambience: warm pendant light over the table, daylight fading in the window.
```

## 7. מפינת האוכל – לכיוון הסלון
תמונת ייחוס: `render_dining_to_living.png`

![render_dining_to_living.png](render_dining_to_living.png)

```
Camera: at the south end of the oak dining table, looking north through the living room. 
Foreground: the long oak table set with ceramic plates, glasses, a linen runner and flowers; chairs on both sides. 
Center: the L-shaped cream sofa and coffee table in front of the wood feature wall with built-in shelving and fireplace. 
Right: floor-to-ceiling glass sliding doors with the garden and deck outside, sunlight entering. 
Left: the white corridor wall with the rounded arch and the start of the staircase. 
Inviting, spacious, magazine-quality interior.
```

---

## הערות
- **ההדמיות הגסות הן מדריך גיאומטרי בלבד.** הצבעים והחומרים בהן אינם סופיים; כל מה שבפרומפט (עץ אלון, קוורץ וכו') הוא הצעה ואפשר להחליף.
- **הקיר של הפרוזדור** הוא קיר מלא בגובה מלא, והקשת בפתח שלו. אם הדגם "פותח" אותו, חזור על ההוראה לשמור על הקיר כפי שהוא.
- **מה לא מוצג בתמונות הייחוס:** מעקה המדרגות, ידיות, תאורה ופרטי גימור. אלה הוספות של הדגם וצריך לאשר אותן בנפרד.
