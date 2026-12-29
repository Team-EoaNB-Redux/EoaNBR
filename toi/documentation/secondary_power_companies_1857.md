# Startup companies for the secondary powers, 1857

120 suggested companies for the 1857 roster (M14), as a companion to `great_power_companies_1857.md`. None of them is in the game yet.

**Which countries these are.** Secondary powers hold places 9 to 16 by power projection. The 1857 start screen names six of them: Qing China, Spain, Sardinia-Piedmont, Sweden, Denmark and Tokugawa Japan. It doesn't say who is 11th or 16th.

I filled those two places with **Belgium** and the **Two Sicilies**, which is a guess. In a January 1859 save made in June 2026, they were 8th and 16th. In the same save the Netherlands was 11th, but the start screen puts it 22nd. The ranking is worked out in play, so it will move.

**How to read it**
- **Limits:** at most 40 companies per country and five per industry. No country here comes close to 40. I stopped where I ran out of companies big enough to matter.
- **Rank** is my order of priority within each country, not a historical ranking.
- **Levels** are suggested gameplay sizes, larger than the real companies. A factory level is about 10,000 workers, a railway level 6,000 and a coal level 1,000.
- **HQ state** is also where the company would hold its levels, unless the row says otherwise. Railways can be spread along their lines.
- **Type** is `public`, `private` or `state`, which are `company_type_public`, `_private` and `_soe` in the code. Public or private is my judgement.
- **†** marks a note that includes a claim from memory, which still needs a source. For `state` companies, check the ownership too.
- **Merged companies:** plants run by one organization share a row, even when they're in different states or industries. The counts by industry use the main one.

## Suggested start sets

If you don't want the full lists, start with these. They are the top-ranked companies in each country.

| Country | Listed | Start with |
|---|---|---|
| Qing China | 11 | Imperial Silk Workshops; Wang Sanwei Trust; Jardine, Matheson & Co. |
| Spain | 19 | Madrid, Zaragoza & Alicante Railway (MZA); La España Industrial; La Maquinista Terrestre y Marítima; Royal Tobacco Factory, Seville; La Constancia (Heredia) |
| Belgium | 18 | John Cockerill & Cie; Belgian State Railways; Société de la Vieille-Montagne; La Lys; Ougrée; Grand-Hornu |
| Sardinia-Piedmont | 8 | Gio. Ansaldo & C.; Sardinian State Railways; Rubattino; Victor Emmanuel Railway |
| Sweden | 26 | Motala Verkstad; Stora Kopparberg; Swedish State Railways; Gävle–Dala Railway; Jönköping Match Factory |
| Denmark | 13 | Zealand Railway Company; Baumgarten & Burmeister; Carlsberg; Royal Greenland Trade |
| Tokugawa Japan | 14 | Sumitomo; Mitsui (Echigoya); Nagasaki Ironworks |
| Two Sicilies | 11 | Royal Works of Pietrarsa; Florio; Mongiana Ironworks; Naples–Portici Railway |

## Companies by industry

| Industry | Qing China | Spain | Belgium | Sardinia-Piedmont | Sweden | Denmark | Tokugawa Japan | Two Sicilies |
|---|---|---|---|---|---|---|---|---|
| `railway` | – | 3 | 3 | 2 | 3 | 1 | – | 2 |
| `textile_mill` | 1 | 2 | 3 | 2 | 3 | 1 | – | 2 |
| `steel_foundry` | – | 4 | 4 | – | 3 | – | 1 | 1 |
| `mechanical_works` | – | 1 | 2 | 1 | 5 | 2 | 2 | 3 |
| `tooling_workshop` | 1 | 1 | – | – | 3 | – | – | 1 |
| `coal` | – | 1 | 3 | – | 1 | – | 1 | – |
| `iron` | – | – | – | – | 1 | – | – | – |
| `copper` | 1 | 1 | – | – | 1 | – | 2 | – |
| `chemicals` | 1 | – | – | – | – | – | – | – |
| `consumer_goods_factory` | 3 | 4 | 2 | 2 | 5 | 5 | 4 | 1 |
| `chemical_plant` | – | – | 1 | – | 1 | – | – | – |
| `port` | 4 | 1 | – | 1 | – | 2 | – | 1 |
| `urban_center` | – | 1 | – | – | – | 1 | 4 | – |
| `entertainment_hub` | – | – | – | – | – | 1 | – | – |
| **Total** | **11** | **19** | **18** | **8** | **26** | **13** | **14** | **11** |

## Qing China (`QNG`, 9th)

Four of these are foreign trading houses, which would fit better as branches of British and American companies. The Qing have neither `tech_machinery` nor `tech_chemistry`, so `mechanical_works` and `chemical_plant` are locked. Taiping territory is a separate country.

| Rank | Company | Industry | Type | HQ state | Levels | Notes |
|---|---|---|---|---|---|---|
| 1 | Imperial Silk Workshops | `textile_mill` | state | South Jiangsu (613) | 1 in South Jiangsu (613); 1 in Hangzhou (1162) | The court workshops at Suzhou and Hangzhou. The third, in Nanjing, was ruined in the Taiping war |
| 10 | Zhang Xiaoquan | `tooling_workshop` | private | Hangzhou (1162) | 0.2 | Hangzhou scissors † |
| 8 | Yunnan Copper Administration | `copper` | state | Yunnan (325) | 1 | Government-controlled copper mines, disrupted by the revolt that began in 1856 † |
| 2 | Wang Sanwei Trust | `chemicals` | private | Sichuan (605) | 1 | Salt wells at Zigong, run by a family trust †. Loose fit: salt has no resource type of its own |
| 6 | Tong Ren Tang | `consumer_goods_factory` | private | Beijing (608) | 0.5 | Beijing medicine maker, founded 1669 |
| 9 | Liubiju | `consumer_goods_factory` | private | Beijing (608) | 0.2 | Beijing sauces and pickles, dating from the Kangxi era. Tradition says 1530 |
| 11 | Neiliansheng | `consumer_goods_factory` | private | Beijing (608) | 0.2 | Beijing shoes and court boots, founded 1853 |
| 3 | Jardine, Matheson & Co. | `port` | private | South Jiangsu (613) | 1 | British-owned. First European firm to open in Shanghai |
| 4 | Russell & Company | `port` | private | South Jiangsu (613) | 0.5 | Largest American trading house in China. Later ran steamships |
| 5 | Dent & Co. | `port` | private | South Jiangsu (613) | 0.5 | British-owned, and Jardine's main rival |
| 7 | Augustine Heard & Co. | `port` | private | Guangzhou (592) | 0.5 | American tea and opium traders |

**Reserves:** None. Workshops were small and family-run, and modern shipyards and arsenals came after 1860.

## Spain (`SPR`, 10th)

Spain now starts with `tech_steam_locomotive`, so its three railways can work. Its first mainland railway opened in 1848. Cuba is part of Spain here.

| Rank | Company | Industry | Type | HQ state | Levels | Notes |
|---|---|---|---|---|---|---|
| 1 | Madrid, Zaragoza & Alicante Railway (MZA) | `railway` | public | Madrid (804) | 1 | Founded 1856. Later one of Spain's two great railways. |
| 9 | Barcelona–Mataró Railway | `railway` | public | Catalonia (165) | 0.5 | Opened 1848. |
| 10 | Langreo Railway | `railway` | public | Asturias (41) | 0.5 | Asturian coal line of the 1850s, the third built in Spain. |
| 2 | La España Industrial | `textile_mill` | public | Catalonia (165) | 1 | Founded 1847. Spain's first joint-stock cotton company |
| 6 | Güell, Ramis & Co. | `textile_mill` | private | Catalonia (165) | 0.5 | Joan Güell's Vapor Vell steam mill, running since 1846 |
| 5 | La Constancia (Heredia) | `steel_foundry` | private | Granada (173) | 0.5 | Málaga ironworks of the Heredia family † |
| 8 | Trubia Arms Factory | `steel_foundry` | state | Asturias (41) | 0.5 | State cannon foundry in Asturias † |
| 12 | Ybarra | `steel_foundry` | private | Basque Country (1059) | 0.5 | Bilbao ironmasters †. One root of the later Altos Hornos de Vizcaya † |
| 13 | Duro & Co. | `steel_foundry` | private | Asturias (41) | 0.5 | Pedro Duro's works at La Felguera, founded about 1857 † |
| 3 | La Maquinista Terrestre y Marítima | `mechanical_works` | public | Catalonia (165) | 0.5 | Barcelona engines and heavy machinery, founded 1855 † |
| 16 | Toledo Arms Factory | `tooling_workshop` | state | New Castille (175) | 0.5 | State swords and blades † |
| 11 | Real Compañía Asturiana de Minas | `coal` | public | Asturias (41) | 1 | Belgian-funded, 1853. Zinc smelter with its own coal mine † |
| 14 | Río Tinto Mines | `copper` | state | Andalusia (169) | 1 | State mines until British investors bought them in 1873 |
| 4 | Royal Tobacco Factory, Seville | `consumer_goods_factory` | state | Andalusia (169) | 1 | Home of Europe's first tobacco factory. State ownership † |
| 17 | Partagás | `consumer_goods_factory` | private | Havanna (1350) | 0.5 | Havana cigars, founded 1845 † |
| 18 | H. Upmann | `consumer_goods_factory` | private | Havanna (1350) | 0.2 | Havana cigars, founded by a German banker |
| 19 | Pickman | `consumer_goods_factory` | private | Andalusia (169) | 0.2 | Seville china at La Cartuja, from 1841 † |
| 7 | Antonio López & Co. | `port` | private | Valencia (167) | 0.5 | Steamers from Alicante, founded about 1857 †. Later the Compañía Trasatlántica |
| 15 | Catalan Gas Lighting Company | `urban_center` | public | Catalonia (165) | 0.5 | Barcelona gas, founded 1843 † |

**Reserves:** Nuevo Vulcano (`mechanical_works`, Barcelona) †. The Northern Railway (Norte) was founded in December 1858, so it suits a later founding.

## Belgium (`BEL`, probably 11th)

Not ranked on the start screen; see the top of this file for why it's here. Its starting technology tier is ahead of most of this group.

| Rank | Company | Industry | Type | HQ state | Levels | Notes |
|---|---|---|---|---|---|---|
| 2 | Belgian State Railways | `railway` | state | Flanders (6) | 1 | Set up by a law of 1834. The main network |
| 11 | Grande Compagnie du Luxembourg | `railway` | public | Flanders (6) | 0.5 | Brussels toward Luxembourg. Founded 1846 |
| 12 | Compagnie du Nord-Belge | `railway` | public | Wallonia (34) | 0.5 | Belgian arm of France's Chemins de fer du Nord, from 1855. If both are added, make this one a branch |
| 4 | La Lys | `textile_mill` | public | Flanders (6) | 1 | Large Ghent flax mill, founded 1838 † |
| 14 | Simonis | `textile_mill` | private | Wallonia (34) | 0.5 | Verviers wool † |
| 17 | Voortman | `textile_mill` | private | Flanders (6) | 0.5 | Ghent cotton † |
| 1 | John Cockerill & Cie | `steel_foundry` | public | Wallonia (34) | 1 | Seraing iron, steel and machinery, founded 1825. A candidate for `mechanical_works` too |
| 5 | Ougrée | `steel_foundry` | public | Wallonia (34) | 0.5 | Ironworks near Seraing, from 1835 |
| 7 | Forges de la Providence | `steel_foundry` | public | Wallonia (34) | 0.5 | Charleroi iron † |
| 9 | Marcinelle & Couillet | `steel_foundry` | public | Wallonia (34) | 0.5 | Charleroi furnaces and coal, from 1835 † |
| 15 | Société du Phénix | `mechanical_works` | public | Flanders (6) | 0.5 | Ghent engines and textile machinery † |
| 16 | Saint-Léonard | `mechanical_works` | public | Wallonia (34) | 0.5 | Liège locomotives † |
| 6 | Grand-Hornu | `coal` | private | Wallonia (34) | 2 | Colliery and model town near Mons, built 1810–1830 |
| 8 | Bois-du-Luc | `coal` | public | Wallonia (34) | 2 | Hainaut colliery, one of Belgium's oldest † |
| 10 | Mariemont | `coal` | public | Wallonia (34) | 2 | Hainaut colliery † |
| 13 | Val-Saint-Lambert | `consumer_goods_factory` | public | Wallonia (34) | 0.5 | Crystal at Seraing, founded 1826 |
| 18 | Boch Frères | `consumer_goods_factory` | private | Wallonia (34) | 0.5 | Keramis pottery at La Louvière, from 1841 † |
| 3 | Société de la Vieille-Montagne | `chemical_plant` | public | Wallonia (34) | 0.5 | Major zinc producer. Loose fit: zinc has no resource type of its own |

**Reserves:** Artois (`consumer_goods_factory`, Leuven) † and De Hemptinne (`textile_mill`, Ghent) †.

## Sardinia-Piedmont (`PIE`, 12th)

Includes Savoy, Nice and Sardinia. Lombardy and Tuscany are separate countries.

| Rank | Company | Industry | Type | HQ state | Levels | Notes |
|---|---|---|---|---|---|---|
| 2 | Sardinian State Railways | `railway` | state | Piedmont (981) | 1 | State network †, including the Turin–Genoa line |
| 4 | Victor Emmanuel Railway | `railway` | public | Savoy (735) | 0.5 | Created in May 1853. Its first lines were in Savoy † |
| 6 | Lanificio Sella | `textile_mill` | private | Piedmont (981) | 0.5 | Biella wool † |
| 7 | Annecy Cotton Works | `textile_mill` | private | Savoy (735) | 0.5 | Large Savoy cotton mill † |
| 1 | Gio. Ansaldo & C. | `mechanical_works` | private | Liguria (158) | 1 | Engineering works at Sampierdarena, Genoa. Founded 1853 |
| 5 | Turin Tobacco Factory | `consumer_goods_factory` | state | Piedmont (981) | 0.5 | State cigars and pipe tobacco † |
| 8 | Cirio | `consumer_goods_factory` | private | Piedmont (981) | 0.2 | Turin food company, founded 1856 |
| 3 | Rubattino | `port` | private | Liguria (158) | 1 | Raffaele Rubattino's Genoa steamers |

**Reserves:** The Turin distillery that became Martini & Rossi (`consumer_goods_factory`) †.

## Sweden (`SWE`, 13th)

Norway is a separate country in the mod, so its firms aren't listed.

| Rank | Company | Industry | Type | HQ state | Levels | Notes |
|---|---|---|---|---|---|---|
| 3 | Swedish State Railways | `railway` | state | Vastergötland (140) | 1 | First main lines from Gothenburg, opened 1856 † |
| 4 | Gävle–Dala Railway | `railway` | public | Norrland (38) | 0.5 | Built 1855–1859. Sweden's first long railway to be completed |
| 23 | Köping–Hult Railway | `railway` | public | Svealand (141) | 0.5 | British-backed line through Örebro, opened from 1856 † |
| 6 | Rosenlund Mill | `textile_mill` | private | Vastergötland (140) | 0.5 | Gothenburg cotton spinning and weaving, from 1847 |
| 15 | Drags | `textile_mill` | private | Smaland (139) | 0.5 | Norrköping wool |
| 17 | Jonsered | `textile_mill` | private | Vastergötland (140) | 0.5 | William Gibson's mill near Gothenburg, from the 1830s |
| 7 | Finspång Works | `steel_foundry` | private | Smaland (139) | 0.5 | For three centuries Sweden's largest cannon foundry |
| 8 | Uddeholm | `steel_foundry` | private | Vastergötland (140) | 0.5 | Värmland ironmaster † |
| 22 | Bofors | `steel_foundry` | private | Svealand (141) | 0.2 | Old ironworks. The cannon came later † |
| 1 | Motala Verkstad | `mechanical_works` | public | Smaland (139) | 1 | Ships, bridges and locomotives. Founded 1822 during work on the Göta Canal |
| 9 | Bolinders | `mechanical_works` | private | Svealand (141) | 0.5 | Stockholm castings and engines, founded 1844 |
| 10 | Göteborgs Mekaniska Verkstad | `mechanical_works` | private | Vastergötland (140) | 0.5 | Gothenburg shipbuilder, founded 1841. Later Götaverken |
| 13 | Kockums | `mechanical_works` | private | Skane (138) | 0.5 | Malmö foundry and workshop, from 1840 † |
| 14 | Nydqvist & Holm | `mechanical_works` | private | Vastergötland (140) | 0.5 | Trollhättan, founded 1847. Water turbines, and later locomotives |
| 18 | Husqvarna | `tooling_workshop` | private | Smaland (139) | 0.5 | Arms works, in private hands since the 1700s † |
| 19 | Carl Gustafs Stads Rifle Factory | `tooling_workshop` | state | Svealand (141) | 0.5 | Eskilstuna firearms † |
| 25 | Skultuna | `tooling_workshop` | private | Svealand (141) | 0.2 | Brassworks near Västerås, founded 1607 |
| 11 | Höganäs | `coal` | public | Skane (138) | 1 | Scania mining company, founded 1797. Mined coal and clay † |
| 12 | Dannemora Mine | `iron` | private | Svealand (141) | 1 | Once one of Sweden's main iron mines. Owned jointly by ironworks † |
| 2 | Stora Kopparberg | `copper` | private | Norrland (38) | 1 | Falun mine, which once met two-thirds of Europe's copper needs. Later iron and timber † |
| 5 | Jönköping Match Factory | `consumer_goods_factory` | public | Smaland (139) | 0.5 | Formed in 1857 by merging six match makers |
| 16 | Holmens Bruk | `consumer_goods_factory` | private | Smaland (139) | 0.5 | Norrköping paper. The business dates from 1609 |
| 20 | Rörstrand | `consumer_goods_factory` | private | Svealand (141) | 0.5 | Stockholm porcelain |
| 24 | Gustavsberg | `consumer_goods_factory` | private | Svealand (141) | 0.2 | Porcelain near Stockholm, from 1826 |
| 26 | Kosta | `consumer_goods_factory` | private | Smaland (139) | 0.2 | Småland glass, from 1742 † |
| 21 | Liljeholmen | `chemical_plant` | private | Svealand (141) | 0.5 | Stearin candles, founded 1839 |

**Reserves:** Bergsund (`mechanical_works`, Stockholm) and Rydboholm (`textile_mill`) †.

## Denmark (`DEN`, 14th)

Schleswig and Holstein are a separate country, so Carlshütte and the Altona–Kiel Railway aren't listed.

| Rank | Company | Industry | Type | HQ state | Levels | Notes |
|---|---|---|---|---|---|---|
| 1 | Zealand Railway Company | `railway` | public | Sjaelland (37) | 1 | Founded 1844. Copenhagen–Roskilde opened in 1847 |
| 9 | Modeweg | `textile_mill` | private | Sjaelland (37) | 0.2 | Cloth mill at Brede, near Copenhagen † |
| 2 | Baumgarten & Burmeister | `mechanical_works` | private | Sjaelland (37) | 0.5 | Copenhagen engines, from 1846 †. Later Burmeister & Wain |
| 11 | Frichs | `mechanical_works` | private | Jutland (99) | 0.2 | Aarhus boilers and engines, founded 1854 |
| 3 | Carlsberg | `consumer_goods_factory` | private | Sjaelland (37) | 0.5 | Brewery founded in 1847 |
| 7 | Royal Porcelain Factory | `consumer_goods_factory` | state | Sjaelland (37) | 0.2 | Royal Copenhagen, founded 1775. State ownership † |
| 10 | Bing & Grøndahl | `consumer_goods_factory` | private | Sjaelland (37) | 0.2 | Copenhagen porcelain, founded 1853 |
| 12 | Holmegaard | `consumer_goods_factory` | private | Sjaelland (37) | 0.2 | Glassworks near Næstved, founded 1825 |
| 13 | Heering | `consumer_goods_factory` | private | Sjaelland (37) | 0.2 | Cherry liqueur, founded 1818. Also ran ships |
| 4 | Royal Greenland Trade | `port` | state | Sjaelland (37) | 0.5 | State trading monopoly with Greenland † |
| 5 | H. P. Prior | `port` | private | Sjaelland (37) | 0.5 | Shipowner, later a co-founder of DFDS |
| 6 | Danish Gas Company | `urban_center` | public | Sjaelland (37) | 0.5 | Founded 1853 with British capital. First gasworks at Odense |
| 8 | Tivoli | `entertainment_hub` | public | Sjaelland (37) | 0.5 | Copenhagen pleasure garden, opened 1843 † |

**Reserves:** None large enough. The Øresund cryolite works opened in 1859.

## Tokugawa Japan (`TSH`, 15th)

Satsuma, Saga and several other domains are separate countries, so Satsuma's Shūseikan works aren't listed. Japan has no `tech_steam_locomotive` and had no railways, so none are listed.

| Rank | Company | Industry | Type | HQ state | Levels | Notes |
|---|---|---|---|---|---|---|
| 13 | Nirayama Furnaces | `steel_foundry` | state | Shizuoku (532) | 0.2 | The shogunate's cannon foundry in Izu, finished in 1857 † |
| 3 | Nagasaki Ironworks | `mechanical_works` | state | Nagasaki (1260) | 0.5 | The shogunate's ship repair and engine works, begun in 1857 † |
| 8 | Ishikawajima Shipyard | `mechanical_works` | state | Tokyo (282) | 0.5 | Edo shipyard, founded 1853 by the Mito domain †. Later IHI |
| 12 | Miike Coal Mine | `coal` | state | Kumamoto (1258) | 1 | Kyushu coal, mined since the Edo period. Run by the local domains † |
| 1 | Sumitomo | `copper` | private | Osaka (1263) | 2 | Has run the Besshi copper mine since 1691. Besshi is on Shikoku, so hold these in Tokushima (1269) |
| 14 | Ashio Copper Mine | `copper` | state | Tokyo (282) | 0.5 | Shogunate mine, well past its peak by 1857 † |
| 7 | Noda Soy Brewers | `consumer_goods_factory` | private | Tokyo (282) | 0.5 | The Mogi and Takanashi families, later Kikkoman † |
| 9 | Higeta | `consumer_goods_factory` | private | Tokyo (282) | 0.2 | Chōshi soy sauce, founded 1616 |
| 10 | Yamasa | `consumer_goods_factory` | private | Tokyo (282) | 0.2 | Chōshi soy sauce, from 1645 † |
| 11 | Gekkeikan | `consumer_goods_factory` | private | Hyogo (531) | 0.2 | Sake brewer at Fushimi, founded 1637 |
| 2 | Mitsui (Echigoya) | `urban_center` | private | Tokyo (282) | 1 | Edo's great cloth shops, plus money-changing † |
| 4 | Daimaru | `urban_center` | private | Yamashiro (1106) | 0.5 | Kyoto cloth shops, founded 1717 † |
| 5 | Shirokiya | `urban_center` | private | Tokyo (282) | 0.5 | One of Edo's three great cloth shops, trading since the 1660s |
| 6 | Matsuzakaya | `urban_center` | private | Shizuoku (532) | 0.5 | The Itō family's Nagoya cloth shops † |

**Reserves:** Kōnoike, an Osaka banking house that started in sake.

## Two Sicilies (`NSC`, probably 16th)

Not ranked on the start screen; see the top of this file for why it's here. The state owned much of its heavy industry.

| Rank | Company | Industry | Type | HQ state | Levels | Notes |
|---|---|---|---|---|---|---|
| 4 | Naples–Portici Railway | `railway` | public | Campania (117) | 0.5 | Italy's first railway, opened in 1839 by the Bayard Company |
| 6 | Royal Railway (Naples–Capua) | `railway` | state | Campania (117) | 0.5 | State line through Caserta, opened from 1843 † |
| 7 | Schlaepfer, Wenner & Co. | `textile_mill` | private | Campania (117) | 0.5 | Swiss-owned cotton mills near Salerno † |
| 11 | San Leucio Silk Works | `textile_mill` | state | Campania (117) | 0.2 | Royal silk colony near Caserta † |
| 3 | Mongiana Ironworks | `steel_foundry` | state | Calabria-Basilicata (156) | 0.5 | The kingdom's main ironworks, founded 1770–71 |
| 1 | Royal Works of Pietrarsa | `mechanical_works` | state | Campania (117) | 1 | Founded 1840. Italy's first locomotive maker |
| 5 | Castellammare Shipyard | `mechanical_works` | state | Campania (117) | 0.5 | The Bourbon royal shipyard |
| 10 | Guppy & Co. | `mechanical_works` | private | Campania (117) | 0.2 | British-founded Naples engineering works, from the 1850s † |
| 9 | Royal Arms Factory, Torre Annunziata | `tooling_workshop` | state | Campania (117) | 0.5 | Founded 1758. The kingdom's main arms maker |
| 8 | Ingham & Whitaker | `consumer_goods_factory` | private | Marsala (1380) | 0.5 | British-owned Marsala wine † |
| 2 | Florio | `port` | private | Sicily (115) | 1 | Palermo steamers †. The family also owned the Oretea foundry (`mechanical_works`, 1840) and a Marsala winery (`consumer_goods_factory`) |

**Reserves:** None.

## Left out

- **Zinc, lead, mercury and tin mines:** the mod has no resource type for them. That rules out Almadén (Spain), Monteponi and Montevecchio (Sardinia) and Gejiu (China). Vieille-Montagne is listed only because it also smelted zinc.
- **Banks:** the Société Générale de Belgique, Rishengchang and the Kōnoike house have no industry to own. Banks are a country-wide system.
- **Jingdezhen's imperial kilns:** wrecked in the Taiping war in 1855 †.
- **Couper's dock at Canton:** destroyed during the Second Opium War, and `mechanical_works` is locked for the Qing anyway.
- **Sicilian sulphur:** a major export, but I found no single company that ran it.

## Before adding them (M14)

1. **Add the industries first.** None of these countries has any industry in state history yet, so every company here needs a plant to hold.
2. **Add deposits for the mines.** None of these countries has coal, iron, copper or chemical deposits yet either.
3. **Test Spain's railway technology.** It was given `tech_steam_locomotive` in its history file on 2026-12-29, which hasn't been checked in-game. It still lacks the two technologies that normally come before it, `tech_high_pressure_steam_engine` and `tech_cast_iron_railways`.
4. **Foreign-owned companies:** the trading houses in China, the Nord-Belge and several others are listed as local companies. M17's branches would fit them better, but `companies_startup_setup` has no example of a startup branch.
5. **Keep the lists short.** Each company a country has makes founding another one harder, so long lists mean fewer new companies later.
6. **For each company:** a name token in `eoanbr_tokens.txt` and `script_enums.txt`, a line in `economy_l_english.yml`, an entry in `companies_startup_setup`, and `owner_companies@` / `owner_sizes@` in state history. `global.company_num` there must equal the last fixed id.

## Sources

- **Company facts:** claims without a † come from the introductions of Wikipedia articles in English, Spanish, Italian, French, Swedish, Danish, Japanese and Chinese.
- **Ranks:** `bookmarks_l_english.yml` for the start screen, and the save `QNG_1859_01_25_22.hoi4` for January 1859.
- **Technologies and state owners:** the country and state history files.
