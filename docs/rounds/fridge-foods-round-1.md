# Fridge foods, round one (issue 39)

The owner scanned a real fridge, and many items came back unknown. About 270 common fridge, freezer and cupboard foods were checked against the graph's names and plurals.

- **55 new ingredients.** Each has its behaviour, its groups and pantry cuisines where clear, and its 21 safety answers. Every answer is unverified, and the stricter answer was taken where a brand may differ (`docs/strict-answers.md` is regenerated).
- **Shopper names added as aliases:** semi-skimmed and whole milk, salted and unsalted butter, sliced and cooked ham, chopped tomatoes, tortilla wraps, sliced bread, beef mince, stock cubes, frozen peas and cured chorizo.
- **Names left out on purpose:**
  - "mince", "sausage" and "wrap": recipe step text already uses them in plain words, so they would turn those steps into issues.
  - "cavolo nero", "roquefort" and "drumstick": each is already its own ingredient.
- **Swaps:** two blind drafters wrote them. I wrote the first draft; a Codex model given only the id lists wrote the second. `./stand-in-merge` kept 73 rows, with contexts differing in 18. 5 pairs are disputed and 88 have one drafter. All are listed below and none was applied. Blueberries, condensed milk, fish fingers, frankfurters, halloumi, kimchi, sweet chilli sauce, tempeh and tikka masala paste still have no row.

## The merge report

```
agreed: 73 rows kept, of which 18 where contexts differ and both were kept
disputed: 5 pairs for the owner
single: 88 pairs only one drafter wrote, not kept
  graph/ingredient/evaporated-milk.json stands in for ingredient/condensed-milk, verdicts-differ
    first: fails when -, not when technique/bake: It is unsweetened and thin, so a pudding neither sweetens nor sets.
    second: works when technique/make-a-custard, not when -: Add sugar and cook the mixture down if the dessert calls for a thick sweet milk base.
  graph/ingredient/frankfurter.json stands in for ingredient/pork-sausage, verdicts-differ
    first: fails when -, not when technique/pan-fry: It is already cooked and finely ground, so it neither browns nor tastes like a fresh sausage.
    second: works when dish/sausage-casserole, not when -: Slice the cooked-style frankfurters and stir them in near the end so they stay juicy.
  graph/ingredient/smoked-salmon.json stands in for ingredient/salmon, verdicts-differ
    first: fails when -, not when technique/sear: It is cured and sliced thin, so it cannot be seared like a fillet.
    second: works when dish/salmon-fishcakes, not when -: Use flaked cooked smoked salmon or finely chop cold-smoked slices and reduce the salt.
  graph/ingredient/sriracha.json stands in for ingredient/sweet-chilli-sauce, verdicts-differ
    first: fails when -, not when technique/glaze: It is much hotter and not sweet.
    second: works when technique/make-dipping-sauce, technique/dip, not when -: Use less sriracha and sweeten the dip to balance its heat.
  graph/ingredient/teriyaki-sauce.json stands in for ingredient/soy-sauce, verdicts-differ
    first: fails when -, not when technique/stir-fry: It is sweet and thick, so it burns and over-sweetens a dish that wants plain soy sauce.
    second: works when technique/stir-fry, technique/marinate-in-soy-sauce, not when -: Teriyaki is sweeter so reduce added sugar and adjust seasoning to taste.
  only one drafter: graph/ingredient/almond-milk.json stands in for ingredient/cream (fails when -, not when technique/whip: Almond milk cannot hold peaks like whipping cream.)
  only one drafter: graph/ingredient/balsamic-vinegar.json stands in for ingredient/sherry-vinegar (works when technique/make-agrodolce, technique/deglaze, not when -: The dish will taste sweeter and lose the characteristic sherry aroma.)
  only one drafter: graph/ingredient/banana.json stands in for ingredient/strawberry (works when technique/garnish, technique/layer-a-cold-dessert, not when -: Sliced banana adds a softer texture and browns after cutting.)
  only one drafter: graph/ingredient/beetroot.json stands in for ingredient/carrot (works when technique/roast, not when -: Beetroot gives a deeper earthy flavour and stains the other vegetables.)
  only one drafter: graph/ingredient/beetroot.json stands in for ingredient/turnip (works when technique/roast, not when -: The roasted vegetables will be sweeter and more earthy.)
  only one drafter: graph/ingredient/blue-cheese.json stands in for ingredient/goat-cheese (works when technique/make-dipping-sauce, technique/garnish, not when -: Blue cheese gives the dish a more pungent salty taste.)
  only one drafter: graph/ingredient/blueberries.json stands in for ingredient/raspberry (works when technique/bake, technique/garnish, technique/layer-a-cold-dessert, not when -: Blueberries are milder and hold their shape better during baking.)
  only one drafter: graph/ingredient/brie.json stands in for ingredient/reblochon (works when dish/tartiflette, not when -: Brie melts into a milder and creamier potato topping.)
  only one drafter: graph/ingredient/buttermilk.json stands in for ingredient/milk (works when dish/pancakes, not when -: The batter will taste tangier and may need its raising agent adjusted.)
  only one drafter: graph/ingredient/butternut-squash.json stands in for ingredient/sweet-potato (works when technique/roast, technique/puree, not when -: The squash is a little wetter and makes a lighter puree.)
  only one drafter: graph/ingredient/camembert.json stands in for ingredient/reblochon (works when dish/tartiflette, not when -: Camembert gives the potatoes a soft topping with a different rind flavour.)
  only one drafter: graph/ingredient/chicken-drumstick.json stands in for ingredient/chicken-breast (fails when -, not when technique/stir-fry: Whole drumsticks cannot be cooked like quick-cooking slices of breast.)
  only one drafter: graph/ingredient/chicken-drumstick.json stands in for ingredient/chicken-wing (works when technique/roast, technique/grill, not when -: Drumsticks are meatier and need longer cooking to reach the bone.)
  only one drafter: graph/ingredient/chicken-wing.json stands in for ingredient/chicken-breast (fails when -, not when technique/fry-a-cutlet: The bones and small amount of meat prevent wings from making flat cutlets.)
  only one drafter: graph/ingredient/chocolate-spread.json stands in for ingredient/peanut-butter (works when technique/spread, not when -: The spread will be sweeter and taste more of chocolate.)
  only one drafter: graph/ingredient/coconut-cream.json stands in for ingredient/cream (works when technique/stir-in-cream, technique/make-a-custard, not when -: The dish will have a noticeable coconut flavour.)
  only one drafter: graph/ingredient/condensed-milk.json stands in for ingredient/evaporated-milk (fails when -, not when technique/make-a-bechamel: Sweetened condensed milk makes a savoury sauce too sweet and thick.)
  only one drafter: graph/ingredient/condensed-milk.json stands in for ingredient/milk (works when dish/sutlac, not when -: Reduce the added sugar and dilute the condensed milk to achieve the intended custard consistency.)
  only one drafter: graph/ingredient/cream-cheese.json stands in for ingredient/mozzarella (fails when -, not when technique/melt-cheese-on-top: Cream cheese softens but cannot form stretchy melted strands.)
  only one drafter: graph/ingredient/cream-cheese.json stands in for ingredient/sour-cream (works when technique/make-dipping-sauce, not when -: Thin the cheese until it is soft enough to dip.)
  only one drafter: graph/ingredient/curry-powder.json stands in for ingredient/tikka-masala-paste (works when technique/cook-in-masala-gravy, technique/fry-masala-base, not when -: Fry the powder with garlic and ginger in oil to supply the missing aromatics.)
  only one drafter: graph/ingredient/doubanjiang.json stands in for ingredient/gochujang (works when technique/stir-fry, technique/fry-the-paste, not when -: Use less paste and add sweetness to balance its saltiness.)
  only one drafter: graph/ingredient/evaporated-milk.json stands in for ingredient/milk (works when technique/make-a-bechamel, technique/make-crepes, not when -: Dilute the evaporated milk with water until it has a milk-like consistency.)
  only one drafter: graph/ingredient/firm-tofu.json stands in for ingredient/tempeh (works when technique/stir-fry, technique/pan-fry, technique/grill, not when -: Press the tofu well for a softer and less nutty result.)
  only one drafter: graph/ingredient/fish-cake.json stands in for ingredient/fish-fingers (works when technique/sandwich, not when -: Fishcakes give a softer filling with more starch.)
  only one drafter: graph/ingredient/fish-fingers.json stands in for ingredient/cod (fails when -, not when technique/poach: They are coated in breadcrumbs, so they cannot be poached or flaked into a sauce.)
  only one drafter: graph/ingredient/fish-fingers.json stands in for ingredient/fish-cake (works when technique/sandwich, not when -: The filling will have crisp breading around pieces of fish.)
  only one drafter: graph/ingredient/fish-fingers.json stands in for ingredient/white-fish (works when dish/fish-and-chips, not when -: Bake the breaded fish separately and omit the fresh fish batter.)
  only one drafter: graph/ingredient/flour-tortilla.json stands in for ingredient/pizza-base (works when technique/bake, not when -: Use a tortilla for a very thin pizza and keep the toppings light so it gets crisp.)
  only one drafter: graph/ingredient/frankfurter.json stands in for ingredient/sausage-meat (fails when -, not when technique/mix-a-meatball-mixture: The cooked sausage cannot bind into a meatball like raw sausage meat.)
  only one drafter: graph/ingredient/fresh-pasta.json stands in for ingredient/lasagne-sheet (works when dish/lasagne-alla-bolognese, not when -: Use fresh pasta sheets cut to fit the baking dish.)
  only one drafter: graph/ingredient/gochujang.json stands in for ingredient/sriracha (works when technique/stir-fry, technique/make-dipping-sauce, not when -: Thin the paste as needed for a sweeter and more fermented chilli flavour.)
  only one drafter: graph/ingredient/gouda.json stands in for ingredient/gruyere (works when technique/gratinate, technique/melt-cheese-on-top, not when -: Choose young Gouda for a smooth melt and milder flavour.)
  only one drafter: graph/ingredient/halloumi.json stands in for ingredient/kefalograviera (works when technique/fry-cheese, not when -: It is milder and squeakier and browns without melting.)
  only one drafter: graph/ingredient/halloumi.json stands in for ingredient/paneer (works when technique/pan-fry, technique/grill, technique/cook-in-masala-gravy, not when -: Halloumi is saltier and has a springier bite.)
  only one drafter: graph/ingredient/hoisin-sauce.json stands in for ingredient/teriyaki-sauce (works when technique/brush-on-a-glaze, not when -: Thin the hoisin slightly for a brushable glaze with stronger bean flavour.)
  only one drafter: graph/ingredient/hot-sauce.json stands in for ingredient/harissa (works when technique/season, not when -: Add hot sauce sparingly because it is thinner and often more acidic.)
  only one drafter: graph/ingredient/kale.json stands in for ingredient/cavolo-nero (works when -, not when -: Curly kale has a coarser texture but a similar earthy flavour.)
  only one drafter: graph/ingredient/kefalograviera.json stands in for ingredient/halloumi (works when technique/fry-cheese, not when -: It softens more in the pan, so flour it and fry it fast.)
  only one drafter: graph/ingredient/kimchi.json stands in for ingredient/cabbage (works when technique/stir-fry, not when -: Drain the kimchi and reduce added salt for a tangier finished dish.)
  only one drafter: graph/ingredient/kimchi.json stands in for ingredient/sauerkraut (works when technique/sandwich, technique/saute, not when -: Kimchi adds chilli heat and a more garlicky fermented flavour.)
  only one drafter: graph/ingredient/marmalade.json stands in for ingredient/honey (works when technique/brush-on-a-glaze, not when -: Loosen the marmalade for brushing and expect a more citrusy glaze.)
  only one drafter: graph/ingredient/mascarpone.json stands in for ingredient/cream-cheese (works when technique/spread, technique/layer-a-cold-dessert, not when -: Mascarpone gives a richer and milder filling.)
  only one drafter: graph/ingredient/milk.json stands in for ingredient/almond-milk (works when technique/make-crepes, technique/whisk-a-batter, technique/make-a-bechamel, not when -: The result will lose its almond flavour.)
  only one drafter: graph/ingredient/milk.json stands in for ingredient/buttermilk (fails when -, not when dish/pancakes: Without added acid the milk cannot activate baking soda in a buttermilk batter.)
  only one drafter: graph/ingredient/milk.json stands in for ingredient/soy-milk (works when technique/make-a-bechamel, technique/make-crepes, technique/whisk-a-batter, not when -: Dairy milk gives a less beany flavour.)
  only one drafter: graph/ingredient/minced-turkey.json stands in for ingredient/minced-chicken (works when -, not when -: Turkey mince may be leaner so adjust the fat if the mixture seems dry.)
  only one drafter: graph/ingredient/mixed-herbs.json stands in for ingredient/basil (fails when -, not when technique/make-a-pesto: Dried mixed herbs cannot provide the fresh leafy bulk needed for basil pesto.)
  only one drafter: graph/ingredient/mixed-herbs.json stands in for ingredient/thyme (works when technique/braise, technique/roast, not when -: The dried blend gives a fuller herbal flavour with less woody thyme aroma.)
  only one drafter: graph/ingredient/mozzarella.json stands in for ingredient/halloumi (fails when -, not when technique/grill: Uncoated mozzarella melts before it can develop a firm grilled crust.)
  only one drafter: graph/ingredient/oat-milk.json stands in for ingredient/cream (fails when -, not when technique/whip: Ordinary oat milk is too low in fat to hold whipped peaks.)
  only one drafter: graph/ingredient/paneer.json stands in for ingredient/halloumi (works when technique/pan-fry, technique/grill, not when -: Paneer is softer and needs more seasoning.)
  only one drafter: graph/ingredient/panko.json stands in for ingredient/rolled-oats (works when technique/mix-a-meatball-mixture, technique/bind-a-filling, not when -: Add the crumbs gradually until the mixture holds together.)
  only one drafter: graph/ingredient/passata.json stands in for ingredient/tomato-paste (works when technique/make-a-tomato-sauce, not when technique/fry-tomato-paste: Use more passata and reduce it to concentrate the tomato flavour.)
  only one drafter: graph/ingredient/peanut-butter.json stands in for ingredient/chocolate-spread (works when technique/spread, not when -: Peanut butter makes the filling nuttier and generally less sweet.)
  only one drafter: graph/ingredient/pepperoni.json stands in for ingredient/chorizo (works when technique/fry-cured-sausage, not when -: Use a dry pepperoni and expect less of the characteristic Spanish paprika flavour.)
  only one drafter: graph/ingredient/pizza-base.json stands in for ingredient/pita-bread (works when technique/toast, not when technique/stuff-a-pita: Toast a cooked thin pizza base and cut it into wedges for dipping.)
  only one drafter: graph/ingredient/pork-sausage.json stands in for ingredient/frankfurter (works when technique/sandwich, technique/grill, not when -: Cook the sausage through before serving and expect a coarser texture.)
  only one drafter: graph/ingredient/potato.json stands in for ingredient/oven-chips (works when technique/bake, not when -: Cut the potatoes into batons and toss them in oil before baking.)
  only one drafter: graph/ingredient/pumpkin.json stands in for ingredient/sweet-potato (works when technique/roast, not when -: It is wetter and less sweet.)
  only one drafter: graph/ingredient/raspberry.json stands in for ingredient/blueberries (works when technique/bake, technique/garnish, technique/layer-a-cold-dessert, not when -: Raspberries make the dish tarter and tend to break down more readily.)
  only one drafter: graph/ingredient/red-curry-paste.json stands in for ingredient/tikka-masala-paste (fails when -, not when dish/chicken-tikka-masala: The Thai herbal and chilli flavours cannot reproduce the Indian masala seasoning.)
  only one drafter: graph/ingredient/red-pepper-paste.json stands in for ingredient/harissa (works when technique/simmer, technique/marinate, not when -: Add chilli and warm spices to make up for its milder flavour.)
  only one drafter: graph/ingredient/rocket.json stands in for ingredient/basil (works when technique/make-a-pesto, not when -: The pesto will have a peppery bitterness and much less basil fragrance.)
  only one drafter: graph/ingredient/rolled-oats.json stands in for ingredient/flour (works when dish/pancakes, not when technique/knead, technique/proof: Grind the oats finely and expect a more tender batter that may need extra liquid.)
  only one drafter: graph/ingredient/salami.json stands in for ingredient/ham (works when technique/sandwich, not when -: The filling will taste stronger and saltier.)
  only one drafter: graph/ingredient/salmon.json stands in for ingredient/smoked-salmon (works when technique/sandwich, not when -: Cook and cool the salmon first for a milder filling without the smoke.)
  only one drafter: graph/ingredient/sauerkraut.json stands in for ingredient/kimchi (works when technique/sandwich, technique/saute, not when -: Add chilli and garlic for some of the flavour missing from plain sauerkraut.)
  only one drafter: graph/ingredient/smoked-haddock.json stands in for ingredient/smoked-mackerel (works when dish/kedgeree, dish/fish-pie, not when -: Cook the haddock through before flaking it into the dish.)
  only one drafter: graph/ingredient/smoked-mackerel.json stands in for ingredient/smoked-salmon (works when technique/sandwich, not when -: Mackerel will give a stronger flavour and a flakier filling.)
  only one drafter: graph/ingredient/soy-milk.json stands in for ingredient/cream (fails when -, not when technique/whip: Ordinary soy milk will not form stable whipped peaks.)
  only one drafter: graph/ingredient/strawberry.json stands in for ingredient/banana (works when technique/garnish, technique/layer-a-cold-dessert, not when -: Strawberries give the dessert a juicier and more acidic fruit layer.)
  only one drafter: graph/ingredient/strawberry.json stands in for ingredient/blueberries (works when technique/bake, technique/garnish, technique/layer-a-cold-dessert, not when -: Chop the strawberries for an evenly distributed but wetter fruit layer.)
  only one drafter: graph/ingredient/sun-dried-tomatoes.json stands in for ingredient/tomato (works when technique/make-a-tomato-sauce, technique/toss-pasta-with-sauce, not when -: Use fewer dried tomatoes and rehydrate them before adding them.)
  only one drafter: graph/ingredient/sweet-chilli-sauce.json stands in for ingredient/sriracha (works when technique/make-dipping-sauce, technique/dip, not when -: The dip will be sweeter and much milder.)
  only one drafter: graph/ingredient/sweetcorn.json stands in for ingredient/cornmeal (fails when -, not when technique/cook-polenta: Fresh sweetcorn lacks the dry ground starch needed to thicken polenta.)
  only one drafter: graph/ingredient/tempeh.json stands in for ingredient/firm-tofu (works when technique/stir-fry, technique/pan-fry, technique/grill, not when -: Tempeh has a nutty flavour and a much chewier bite.)
  only one drafter: graph/ingredient/tempeh.json stands in for ingredient/minced-beef (works when technique/brown-mince, not when -: Crumble the tempeh and add oil and seasoning to help it brown.)
  only one drafter: graph/ingredient/tempeh.json stands in for ingredient/silken-tofu (fails when -, not when technique/puree: Tempeh remains grainy and cannot give the silky texture of blended tofu.)
  only one drafter: graph/ingredient/tempeh.json stands in for ingredient/tofu (works when technique/stir-fry, technique/pan-fry, not when -: It is denser and nuttier and holds its shape better.)
  only one drafter: graph/ingredient/teriyaki-sauce.json stands in for ingredient/hoisin-sauce (works when technique/brush-on-a-glaze, not when -: Brush on the thinner sweeter soy glaze as it reduces on the food.)
  only one drafter: graph/ingredient/tikka-masala-paste.json stands in for ingredient/curry-powder (works when technique/cook-in-masala-gravy, technique/fry-masala-base, not when -: The paste contributes moisture and aromatics so adjust the added seasonings.)
  only one drafter: graph/ingredient/tikka-masala-paste.json stands in for preparation/garam-masala (works when technique/bloom-ground-spices, not when -: It brings oil, tomato, garlic and ginger too, so cut back on them and fry it a little longer.)
  only one drafter: graph/ingredient/tofu.json stands in for ingredient/tempeh (works when technique/stir-fry, not when -: It is softer; press it and fry it gently.)
  only one drafter: graph/ingredient/tomato.json stands in for ingredient/sun-dried-tomatoes (works when technique/toss-pasta-with-sauce, not when -: Cook chopped fresh tomatoes down to concentrate their flavour and remove excess water.)
  only one drafter: graph/ingredient/turkey-breast.json stands in for ingredient/chicken-thigh (fails when -, not when technique/slow-cook: The lean breast meat tends to dry out during long thigh-style cooking.)
  only one drafter: graph/ingredient/white-fish.json stands in for ingredient/fish-fingers (works when dish/fish-and-chips, not when -: Coat the fish fillets and cook them through for a larger fish portion.)
  only one drafter: graph/ingredient/wholegrain-mustard.json stands in for ingredient/yellow-mustard (works when technique/sandwich, technique/spread, not when -: The mustard will taste more rustic and have a seedy texture.)
```
