import json
G = ("At the far left edge, small in the lower corner, the two tiny guide chibis (girl with red beret and chestnut bob, boy with brass goggles and messy black hair) "
     "wearing {cos}, {help}; they take up less than one tenth of the frame. ")
SCN = {
 0: ("a huge photorealistic three-tier human pyramid in front of the real Palace of Versailles: on top a few plump French bishops in purple robes and powdered-wig nobles in silk lounging on velvet cushions with cake, in the middle more nobles, at the bottom a long line of exhausted French peasants and townspeople in rough clothes holding up the whole pyramid, golden late-afternoon light, strong shadows",
     "1780s peasant smocks", "pointing up at the pyramid in disbelief", "a fat cat sleeps on a noble's cushion"),
 1: ("a French peasant family in a muddy 18th-century village street carries enormous heavy sacks labeled with coins on their backs while a royal tax collector in a tricorn hat piles on more sacks, behind them a cracked royal treasury chest overflowing with debt notes, dramatic stormy sky, photorealistic stone cottages",
     "peasant clothes", "helping lift a sack", "a small dog tugs the tax collector's coat"),
 2: ("inside the real Jeu de Paume tennis court hall in Versailles, 1789: a crowd of Third Estate deputies in black coats raise their right hands together swearing an oath, one leader standing on a table reading the oath, sunlight through high windows, dramatic chiaroscuro, photorealistic architecture",
     "black deputy coats", "holding a quill and ink for the deputies", None),
 4: ("in a grand Parisian assembly hall, a giant glowing parchment of the Declaration of the Rights of Man held up by deputies, citizens of every class looking up in awe, golden light shining from the parchment, photorealistic neoclassical columns",
     "revolutionary tricolor sashes", "holding the bottom corners of the parchment", None),
 5: ("the National Assembly in session in a photorealistic French hall: Third Estate deputies counting raised hands one by one while nobles and clergy on the other side look shocked, a large wooden ballot box, warm candle light and deep shadows",
     "deputy coats", "counting raised hands on their fingers", None),
 6: ("King Louis XVI (round face, powdered white wig, blue royal coat with gold fleur-de-lis) signs a thick constitution book at a desk while deputies of the Legislative Assembly stand around him, his crown placed on top of the book, photorealistic Tuileries palace room, chiaroscuro",
     "court clothes", "offering the king a quill", "a fluffy white cat sits on the desk"),
 7: ("French revolutionary volunteer soldiers in blue coats and red-white-blue cockades marching out of Paris to the frontier, in the distance Austrian soldiers in white coats and Prussian soldiers in dark blue coats approaching across real French countryside fields, dramatic clouds, no weapons fired",
     "small blue volunteer coats", "waving goodbye from a roadside fence", "a dog trots along beside the marching soldiers"),
 8: ("an empty royal throne in a photorealistic Tuileries hall with a golden crown left alone on the seat, members of the National Convention in dark coats proclaiming the Republic, crowds cheering outside tall windows, single beam of light on the empty throne, dramatic shadows",
     "sans-culotte striped trousers and red caps tucked under their arms", "peeking at the empty throne from behind a column", None),
 9: ("Robespierre (thin face, neatly powdered wig, pale green striped coat, round spectacles) giving a fiery speech at the Jacobin Club podium, stern Jacobins behind him, anxious citizens hiding behind pillars, dark moody candlelight with deep red tones, photorealistic old monastery hall",
     "plain citizen clothes", "hiding behind a pillar looking worried", None),
 10: ("Robespierre (thin face, powdered wig, pale green striped coat) being turned away and surrounded by angry Convention deputies who point at him, papers flying, his podium tipping over, dramatic chiaroscuro in a photorealistic French assembly hall, July 1794",
     "deputy coats", "covering their eyes with their hands", None),
 11: ("five French Directors in fancy red plumed hats sitting on one long wobbly bench that is cracking in the middle, behind them young general Napoleon Bonaparte (slim, long straight dark hair, bicorne hat, dark blue general's uniform with gold embroidery) stepping in confidently with grenadiers, photorealistic Luxembourg Palace hall",
     "Directory-era clothes", "steadying one leg of the wobbly bench", None),
 13: ("Emperor Napoleon (bicorne hat, dark blue uniform, hand in his waistcoat) proudly presenting a giant leather-bound Civil Code book on a stand, beside it a golden balance scale perfectly level, French citizens of all classes standing equal in a line, photorealistic marble hall, warm light",
     "Empire-era clothes", "polishing the golden scale", "a small penguin in a tiny bow tie waddles past the line"),
 15: ("the Congress of Vienna: European diplomats in elegant uniforms and sashes around a large map table in a photorealistic baroque Viennese palace ballroom with crystal chandeliers, Metternich (tall, curly grey hair, dark diplomatic coat with medals) turning a giant clock hand backwards, waltzing couples in the background",
     "ball gown and tailcoat", "peeking from behind a curtain", None),
 16: ("Paris street barricades of 1830 and 1848: citizens in top hats and worker's caps stacking furniture and carts on real cobblestone streets, the old king Charles X (white hair, royal mantle) hurrying away into a carriage, sunrise over photorealistic Parisian buildings, smoke and dramatic light, no weapons",
     "19th-century worker clothes", "carrying a chair to the barricade", "a cat watches from a balcony"),
 17: ("London 1830s-1840s: a huge crowd of British workers in flat caps carrying an enormous rolled petition, the People's Charter, toward the real Houses of Parliament and Big Ben, a gentleman in a top hat unrolling another reform scroll, overcast sky breaking into sunlight, photorealistic",
     "Victorian worker clothes", "helping carry the end of the giant petition", "a bulldog walks with the crowd"),
 18: ("Napoleon's Grande Armée retreating through deep snow in the Russian winter, French soldiers in tattered blue coats wrapped in blankets, Napoleon (bicorne hat, grey greatcoat) on a tired white horse, burning Moscow glowing on the horizon, blizzard, photorealistic snowy landscape",
     "fur hats and winter coats", "sharing a blanket and shivering", "a small penguin marches confused in the snow"),
}
TAIL = (" The historical event and figures are the main subject, large and centered in sharp focus; all other people are distinct historical characters without berets or goggles. "
        "Cute 3D vinyl chibi characters with big shiny eyes and expressive faces, photorealistic real-world architecture and landscape, cinematic chiaroscuro lighting, rich detail, life-size scene on real ground"
        " --ar 16:9 --v 7 --sref https://cdn.midjourney.com/bd46a4c0-520b-4186-965c-b197710d0de9/0_3.png --sw 60"
        " --oref https://cdn.midjourney.com/eac404a5-1e75-4af3-823d-807941da150c/0_0.png --ow 12"
        " --no text, letters, flags, diorama, tabletop, blood")
out = {}
for k, (scene, cos, hlp, ani) in SCN.items():
    p = scene + ". " + (ani + ". " if ani else "") + G.format(cos=cos, help=hlp) + TAIL
    out["02R%02d" % k] = p
json.dump(out, open("p02r.json", "w"), ensure_ascii=False, indent=1)
print(len(out)); print(out["02R09"])
