# Kolonnu un statņu pamatnes

Pamatne nodod kolonnas vai statņa spiedi, stiepi, momentu un bīdi betonam caur pamatnes plāksni, javu, enkuriem un, ja vajag, bīdes izcilni. Plāksni, javu un skrūves pārbauda pēc **LVS EN 1993-1-8** (6.2.5., 6.2.6.9.–6.2.6.12. un 6.2.8. punkts), enkurus betonā pēc **LVS EN 1992-4** (skat. [Iebetonētas detaļas un enkuri](../08-dzelzsbetons/08-iebetonetas-detalas.md)).

<figure class="sk-cell">
<svg class="weld-fig" viewBox="0 0 460 300" width="460" role="img" aria-label="Kolonnas pamatne ar javas slāni, enkuriem un bīdes izcilni ligzdā"><path class="sk-plate" d="M40 122 H172 V204 H288 V122 H420 V270 H40 Z"/><path class="sk-plate sk-dashed" d="M90 100 H370 V122 H288 V204 H172 V122 H90 Z"/><rect class="sk-fill" x="90" y="88" width="280" height="12"/><path class="sk-line" d="M190 88 V20 M200 88 V20 M260 88 V20 M270 88 V20 M185 20 H275"/><path class="sk-line" d="M205 100 V180 M213 100 V180 M247 100 V180 M255 100 V180 M205 180 H213 M247 180 H255 M213 137 H247 M213 143 H247"/><path class="sk-line" d="M120 74 V245 M340 74 V245 M110 245 H130 M330 245 H350 M112 80 H128 M332 80 H348"/><path class="sk-ext" d="M370 100 H440 M420 122 H440 M255 180 H410"/><path class="sk-thin" d="M404 122 V180 M400 126 L408 118 M400 184 L408 176 M434 92 V130 M430 104 L438 96 M430 126 L438 118"/><path class="sk-line" d="M285 40 H330 M321 36 L331 40 L321 44"/><text class="sk-text" x="336" y="44">V<tspan class="sk-sub" dy="3">Ed</tspan></text><text class="sk-text" x="440" y="115">t<tspan class="sk-sub" dy="3">g</tspan></text><text class="sk-text" x="374" y="156">d<tspan class="sk-sub" dy="3">eff</tspan></text><text class="sk-label" x="46" y="290">Betons</text><path class="sk-thin" d="M150 111 L84 60"/><text class="sk-label" x="56" y="56">Java</text><path class="sk-thin" d="M209 172 L160 232"/><text class="sk-label" x="136" y="244">Izcilnis ligzdā</text></svg>
</figure>

---

## Javas slānis

| Lielums | Prasība vai ieteikums | Avots |
| :--- | :--- | :--- |
| Biezums \\(t_g\\) | parasti 25–50 mm, lai javu varētu iepildīt un izlīdzināt līmeni | SCI P460 1.9.8 |
| Stiprība, lai lietotu \\(\beta_j = 2/3\\) | \\(f_{ck,g} \ge 0.2 \cdot f_{ck}\\) un \\(t_g \le 0.2 \cdot\\) plāksnes mazākā izmēra | LVS EN 1993-1-8 6.2.5(7) |
| Ja \\(t_g > 50\\) mm | \\(f_{ck,g} \ge f_{ck}\\) | LVS EN 1993-1-8 6.2.5(7) |
| Lai enkuri strādātu bīdē bez spēka pleca | \\(t_g \le d/2\\), \\(f_{ck,g} \ge f_{ck}\\) un \\(\ge 30\text{ N/mm}^2\\) | EN 1992-4 6.2.2.3(1) |

Praksē lieto bezrukuma cementa javu, kas nav vājāka par betonu. Lielām plāksnēm (virs 700 × 700 mm) paredz 50 mm atveri gaisa izplūdei.

> **Svarīgi:** 30 mm java un M20 enkurs (\\(d/2 = 10\\) mm) nozīmē, ka enkuri bīdē strādā **ar spēka plecu**, un to nestspēja ir daudz mazāka. Tas ir biežākais iemesls, kāpēc vajadzīgs bīdes izcilnis.

---

## Spiede un plāksnes biezums

Spiedi nodod tikai josla ap profila sieniņām un plauktiem. Tās platums uz katru pusi (LVS EN 1993-1-8 (6.5)):

\\[c = t_p \cdot \sqrt{\frac{f_y}{3 \cdot f_{jd} \cdot \gamma_{M0}}}\\]

\\[f_{jd} = \beta_j \cdot \alpha \cdot f_{cd}, \qquad \alpha = \sqrt{\frac{A_{c1}}{A_{c0}}} \le 3\\]

- \\(\beta_j = 2/3\\), ja izpildītas javas prasības tabulā augstāk.
- \\(\alpha\\) ir betona lokālās spiedes palielinājums pēc LVS EN 1992-1-1 6.7. Tas samazinās, ja plāksne ir tuvu malai. Ja pamatne aizņem gandrīz visu betona kolonnas augšu, \\(\alpha \approx 1.0\\).
- Latvijā \\(\alpha_{cc} = 0.85\\), tāpēc C25/30 betonam \\(f_{cd} = 14.2\\) un C30/37 betonam \\(f_{cd} = 17.0\text{ N/mm}^2\\).
- Nestspēja \\(N_{Rd} = f_{jd} \cdot A_{eff}\\), kur \\(A_{eff}\\) ir joslu kopējais laukums bez pārklāšanās un ne ārpus plāksnes.

---

## Stiepe un moments

- Momentu sadala spiedes un stiepes pārī: spiede zem viena plaukta, stiepe enkuros otrā pusē. Plecs ir ne lielāks par attālumu no spiestā laukuma centra līdz stiepto enkuru centram (6.2.6.12(2)).
- Stieptajā pusē pārbauda plāksnes lieci (ekvivalents T-profils), enkura tēraudu un šuves. Atraušanas papildspēkus (*prying*) plāksnes biezuma noteikšanā neņem vērā, bet enkuru spēkos tos ieskaita (6.2.6.11(2)).
- Betona pusē enkuriem pārbauda konusu, izraušanu, šķelšanos un izsišanu vai paredz papildu stiegrojumu.
- Montāžas laikā kolonna bieži stāv brīvi. Četri enkuri ir drošāks risinājums nekā divi arī tad, ja aprēķinā pamatne ir šarnīrs.

---

## Bīde: kas to uzņem

| Ceļš | Nestspēja | Kad drīkst lietot |
| :--- | :--- | :--- |
| 1. Berze | \\(F_{f,Rd} = C_{f,d} \cdot N_{c,Ed}\\), cementa-smilšu javai \\(C_{f,d} = 0.20\\) | Tikai ar **vienlaicīgo minimālo** spiedi. Ja kolonna ir stiepta, berze ir nulle. |
| 2. Enkuri | \\(F_{vb,Rd}\\) pēc 6.2.2(7) un betona pārbaudes pēc EN 1992-4 | Ja urbumi nav palielināti vai uzliktas piemetinātas paplāksnes, un ievērots spēka plecs javā |
| 3. Bīdes izcilnis | skat. zemāk | Ja ar pirmajiem diviem nepietiek vai pamatne ir stiepta |
| 4. Iebetonēšana ligzdā vai atbalsts grīdas plātnē | pēc LVS EN 1992-1-1 | Ja secība un pagaidu stāvoklis to pieļauj |

- **Skrūves bīde** (6.2.2(7)): mazākā no \\(F_{v,Rd}\\) pēc 3.4. tabulas un \\(F_{2,vb,Rd} = \alpha_b \cdot f_{ub} \cdot A_s / \gamma_{M2}\\), kur \\(\alpha_b = 0.44 - 0.0003 \cdot f_{yb}\\).
- **Berzes un enkuru summu** \\(F_{f,Rd} + n \cdot F_{vb,Rd}\\) LVS EN 1993-1-8:2005 atļauj, ja urbumi nav palielināti (6.2.2(5), (8)). EN 1992-4 enkuru aprēķinā berzi neņem vērā, tāpēc betona pārbaudēs (malas lūzums, izcelšana) drošāk visu bīdi likt uz enkuriem.
- **Palielināti urbumi** (parasti \\(d + 6\\) mm montāžas pielaidei) nozīmē, ka ne visi enkuri balstās vienlaikus. Tad pēc montāžas piemetina paplāksnes ar normālu urbumu vai bīdi uzņem citādi.
- **Izcilni un enkurus bīdē nesummē.** Izcilni projektē visam bīdes spēkam, jo tā stingums ir daudz lielāks.

*Jaunajā EN 1993-1-8:2024 berzes koeficients ir 0.3 (pēc SCI P460). Kamēr aprēķins ir pēc 2005. gada redakcijas, lieto 0.20.*

---

## Bīdes izcilnis (shear key)

Izcilnis ir īss I profila vai plāksnes gabals, kas piemetināts pamatnes apakšā un ievietots ligzdā betonā. LVS EN 1993-1-8:2005 to tikai piemin (6.2.2(5), 6.2.8.1(5)) un prasa pārbaudīt betona spiedi pēc EN 1992. Zemāk dotais aprēķins ir inženiertehniska metode no **SCI P460 4.4. sadaļas**.

### Pieņēmumi
- Javas slānis zem plāksnes **nestrādā**: \\(d_{eff}\\) mēra tikai betonā.
- Spiediens pa \\(d_{eff}\\) ir vienmērīgs un nepārsniedz \\(f_{cd}\\) vājākajam no betona un ligzdas javas.
- I profilam spiedi uzņem abi plaukti, vienkāršai plāksnei tikai viena virsma.

### Pārbaudes

| Pārbaude | I profila izcilnis | Plāksnes izcilnis |
| :--- | :---: | :---: |
| Betona spiede | \\(V_{Ed} \le 2 \cdot b_n \cdot d_{eff} \cdot f_{cd}\\) | \\(V_{Ed} \le b_n \cdot d_{eff} \cdot f_{cd}\\) |
| Moments pie pamatnes plāksnes | \\(M_{sec} = V_{Ed} \cdot (t_g + d_{eff}/2)\\) | tāpat |
| Izciļņa liece | plaukta spēks \\(\dfrac{M_{sec}}{h_n - t_{f,n}} \le b_{eff} \cdot t_{f,n} \cdot \dfrac{f_y}{\gamma_{M0}}\\) | \\(M_{sec} \le \dfrac{b_n \cdot t_n^2}{4} \cdot \dfrac{f_y}{\gamma_{M0}}\\) |
| Izciļņa bīde | \\(V_{Ed} \le \dfrac{A_{v,n} \cdot f_y}{\sqrt{3} \cdot \gamma_{M0}}\\) | \\(V_{Ed} \le \dfrac{b_n \cdot t_n \cdot f_y}{\sqrt{3} \cdot \gamma_{M0}}\\) |
| Šuves | plauktu šuves plaukta spēkam, sieniņas šuves bīdei | šuves abās pusēs momentam un bīdei |

kur \\(b_n\\) ir izciļņa platums perpendikulāri spēkam, \\(h_n\\) profila augstums spēka virzienā, bet \\(b_{eff} \le b_n\\) ir plaukta daļa, no kuras spēks caur plāksni nonāk kolonnas sieniņā (izkliede 1:3.5).

> **Svarīgi:** Moments \\(M_{sec}\\) nepazūd. To pieskaita pamatnes momentam, tāpēc vienā pusē pieaug enkuru stiepe, otrā spiede zem plāksnes. Pārbauda arī kolonnas sieniņu virs izciļņa.

### Izmēri un ligzda
- \\(60\text{ mm} \le d_{eff} \le 1.5 \cdot h_n\\) un \\(h_n \le 0.4 \cdot h_c\\), kur \\(h_c\\) ir kolonnas profila augstums (Access Steel SN021a). Plaukta biezums ir vismaz \\(b_n/20\\).
- Ligzda ir vismaz 50 mm lielāka par izcilni, lai būtu vieta pielaidei un javai.
- Plāksnē abās pusēs izciļņa sieniņai paredz 50 mm atveres javas iepildīšanai un gaisam.
- Montāžas paliktņus liek plāksnes malās, nevis zem izciļņa.
- Ligzdai jāietilpst starp kolonnas vai pamata stiegrām. To pārbauda **pirms** izciļņa izvēles; ligzda nedrīkst pārgriezt garenstieņus vai skavas.

### Ja izcilnis ir tuvu malai
SCI P460 metode betona atšķelšanos malas virzienā **neaptver**. Betona kolonnas galvā, cokolā vai šaurā sijā bīdes spēku no izciļņa ievada elementā ar stiegrojumu pēc spiesto un stiepto stieņu modeļa (LVS EN 1992-1-1 6.5). Horizontālām skavām vai U stieņiem, kas aptver ligzdu, vajag vismaz

\\[A_s = \frac{V_{Ed}}{f_{yd}}\\]

un pilnu enkurojumu abpus iespējamai plaisai. Ja stieņi ir zemāk par spēka līniju, spēku palielina, kā aprakstīts [papildu stiegrojuma sadaļā](../08-dzelzsbetons/08-iebetonetas-detalas.md#papildu-stiegrojums).

> **Piemērs (HEB 100 izcilnis):**
> \\(V_{Ed} = 80\\) kN, betons C25/30 (\\(f_{cd} = 14.2\text{ N/mm}^2\\)), java \\(t_g = 30\\) mm, \\(d_{eff} = 70\\) mm, tērauds S355. Kopējais izciļņa garums ir 100 mm.
> - Betons: \\(2 \cdot 100 \cdot 70 \cdot 14.2 = 198\text{ kN} \ge 80\text{ kN}\\).
> - Moments: \\(M_{sec} = 80 \cdot (0.030 + 0.035) = 5.2\text{ kNm}\\).
> - Plaukta spēks: \\(5.2 / (0.100 - 0.010) = 58\text{ kN}\\), plaukta nestspēja pilnā platumā \\(100 \cdot 10 \cdot 355 = 355\text{ kN}\\). Pie šaurāka \\(b_{eff}\\) to proporcionāli samazina.
> - Sieniņas bīde: \\(100 \cdot 6 \cdot 355 / \sqrt{3} = 123\text{ kN} \ge 80\text{ kN}\\).
> - Atsevišķi jāpārbauda šuves, kolonnas sieniņa, enkuri ar papildu momentu un betona mala.

---

## Statņi uz betona malas vai kolonnas galvas

- Maziem statņiem (parapeti, fahverks, jumta iekārtu balsti) spiede ir maza, tāpēc uz berzi nepaļaujas.
- Vispirms pārbauda malas lūzumu bīdē un enkuru vietu starp stiegrām, tikai pēc tam plāksnes biezumu.
- Ja enkuri vieni bīdi neuztur, salīdzina trīs risinājumus: plānāka java (\\(t_g \le d/2\\)), cilpas ap enkuriem vai bīdes izcilnis. Izcilnis mazā kolonnā bieži neietilpst stiegrojumā.
- Zem jumta seguma vai grīdas pamatne jāaizsargā pret mitrumu un koroziju; uzgriežņiem jāatstāj vieta atslēgai.

---

## Pārbaudes saraksts

1. Slodžu kombinācija ar **minimālo spiedi un maksimālo bīdi**, kā arī kombinācija ar atraušanu.
2. Javas biezums un stiprība norādīti rasējumā.
3. Urbumu izmērs un paplāksnes atbilst pieņemtajam bīdes ceļam.
4. Enkuri, izciļņa ligzda, garenstieņi un skavas uzzīmēti kopā vienā griezumā un plānā.
5. Skavas zem pamatnes sabiezinātas vismaz enkuru garumā.
6. Ir vieta atslēgai, paplāksnei un javas iepildīšanai.

---

**Avoti:** LVS EN 1993-1-8:2005; EN 1992-4:2018; LVS EN 1992-1-1:2005 un NA:2019; [SCI P460](https://steelconstruction.info/upload/SCI_P460.pdf) (kolonnu pamatnes ar bīdes izcilni); Access Steel SN021a.
