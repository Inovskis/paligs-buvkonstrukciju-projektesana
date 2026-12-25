# Iebetonētas detaļas un enkuri

Tērauda detaļas betonā (ieliekamās plāksnes ar galviņtapām, enkurskrūves, ķīmiskos un mehāniskos enkurus) pārbauda pēc **LVS EN 1992-4**. Standartā ir pārbaužu saraksts un formulas, bet konkrētā izstrādājuma vērtības (\\(N_{Rk,s}\\), \\(V_{Rk,s}\\), \\(N_{Rk,p}\\), \\(k_{cr,N}\\), \\(c_{cr,N}\\), \\(k_7\\), \\(k_8\\), \\(c_{min}\\), \\(s_{min}\\), \\(h_{min}\\)) ņem no tā Eiropas tehniskā novērtējuma (ETA).

> **Svarīgi:** Punktu numuri un ieteicamie koeficienti šajā sadaļā ir no EN 1992-4:2018. Pirms aprēķina pārbaudi, vai ir spēkā Latvijas nacionālais pielikums ar citām vērtībām.

---

## Galvenie principi

- **Pieņem saplaisājušu betonu**, ja nav pierādīts pretējais. Aprēķinā lieto \\(f_{ck} \le 60\text{ N/mm}^2\\), arī ja betons ir stiprāks (7.1(2)).
- **Berzi zem plāksnes neņem vērā** (6.1(3)). Par berzi kolonnu pamatnēs skat. [Kolonnu un statņu pamatnes](../09-terauds/07-pamatnes.md).
- **Plāksnei jābūt stingai.** Lineāru spēku sadalījumu starp enkuriem drīkst lietot, ja plāksne paliek elastīga un tās deformācija ir niecīga pret enkuru pārvietojumu (6.2.1). Ja plāksne ir tieva, jārēķina arī atraušanas papildspēki (*prying*).
- **Betona pārbaudēs svarīga ir ekscentricitāte.** Ja grupas enkuri nav noslogoti vienādi, betona konusa nestspēju samazina ar \\(\psi_{ec,N}\\).
- **Malas attālumus un soļus uzdod tikai ar plus pielaidi** (7.1(6)). Rasējumā norāda minimālo vērtību.

### Parciālie koeficienti (4.1. tabula, pastāvīga situācija)

| Sabrukuma veids | Koeficients |
| :--- | :---: |
| Enkura tērauds, stiepe | \\(\gamma_{Ms} = 1.2 \cdot f_{uk}/f_{yk} \ge 1.4\\) |
| Enkura tērauds, bīde (\\(f_{uk} \le 800\text{ N/mm}^2\\) un \\(f_{yk}/f_{uk} \le 0.8\\)) | \\(\gamma_{Ms} = f_{uk}/f_{yk} \ge 1.25\\) |
| Enkura tērauds, bīde (pārējie) | \\(\gamma_{Ms} = 1.5\\) |
| Betona konuss, malas lūzums, izsišana, izcelšana | \\(\gamma_{Mc} = 1.5 \cdot \gamma_{inst}\\) |
| Izraušana, šķelšanās | \\(\gamma_{Mp} = \gamma_{Msp} = \gamma_{Mc}\\) |
| Papildu stiegrojums | \\(\gamma_{Ms,re} = 1.15\\) |

*Iebetonētām galviņtapām \\(\gamma_{inst} = 1.0\\). Pēcuzstādāmiem enkuriem stiepē \\(\gamma_{inst} \ge 1.0\\) dots ETA.*

---

## Malas attālumi un soļi

<figure class="sk-cell">
<svg class="weld-fig" viewBox="0 0 680 235" width="680" role="img" aria-label="Betona konuss stiepē un malas lūzums bīdē ar papildu stiegrojumu"><rect class="sk-plate" x="20" y="60" width="290" height="135"/><path class="sk-line sk-dashed" d="M45 60 L165 140 L285 60"/><rect class="sk-fill" x="135" y="52" width="60" height="8"/><path class="sk-line" d="M165 60 V138 M165 52 V24 M161 31 L165 22 L169 31"/><rect class="sk-fill" x="156" y="137" width="18" height="6"/><path class="sk-line" d="M132 188 V76 Q132 70 138 70 H192 Q198 70 198 76 V188"/><path class="sk-ext" d="M165 140 H330 M285 60 V40 M310 60 H330"/><path class="sk-thin" d="M325 60 V140 M321 64 L329 56 M321 144 L329 136 M200 44 H285 M281 48 L289 40"/><text class="sk-text" x="331" y="104">h<tspan class="sk-sub" dy="3">ef</tspan></text><text class="sk-text" x="222" y="38">1.5 h<tspan class="sk-sub" dy="3">ef</tspan></text><text class="sk-text" x="173" y="30">N<tspan class="sk-sub" dy="3">Ed</tspan></text><text class="sk-label" x="20" y="215">Stiepe: konuss un papildu skavas (≤ 0.75 h<tspan class="sk-sub" dy="3">ef</tspan><tspan dy="-3"> no</tspan> enkura)</text><path class="sk-plate" d="M380 60 H620 V195 H380 Z"/><path class="sk-line sk-dashed" d="M556 60 L620 156"/><rect class="sk-fill" x="526" y="52" width="60" height="8"/><path class="sk-line" d="M556 60 V138 M586 56 H640 M631 52 L641 56 L631 60"/><rect class="sk-fill" x="547" y="137" width="18" height="6"/><path class="sk-line" d="M400 70 H556 Q563 70 563 76 Q563 82 556 82 H400"/><path class="sk-ext" d="M556 52 V26 M620 60 V26 M620 156 H660"/><path class="sk-thin" d="M556 32 H620 M552 36 L560 28 M616 36 L624 28 M652 60 V156 M648 64 L656 56 M648 160 L656 152"/><path class="sk-ext" d="M620 60 H660"/><text class="sk-text" x="582" y="27">c<tspan class="sk-sub" dy="3">1</tspan></text><text class="sk-text" x="626" y="112">1.5c<tspan class="sk-sub" dy="3">1</tspan></text><text class="sk-text" x="626" y="48">V<tspan class="sk-sub" dy="3">Ed</tspan></text><text class="sk-label" x="380" y="215">Bīde pret malu: malas lūzums un cilpa ap enkura kātu</text></svg>
</figure>

| Situācija | Robeža | Kas notiek, ja attālums ir mazāks |
| :--- | :---: | :--- |
| Mala, stiepe | \\(c_{cr,N} = 1.5 \cdot h_{ef}\\) | Konuss tiek nogriezts, nestspēju samazina ar \\(A_{c,N}/A^0_{c,N}\\) un \\(\psi_{s,N}\\) |
| Solis, stiepe | \\(s_{cr,N} = 3 \cdot h_{ef}\\) | Konusi pārklājas, enkuri strādā kā grupa |
| Galviņtapa tuvu malai | \\(c \le 0.5 \cdot h_{ef}\\) | Papildus jāpārbauda sānu izsišana (*blow-out*, 7.2.1.8) |
| Solis, bīde pret malu | \\(s \le 3 \cdot c_1\\) | Lūzuma ķermeņi pārklājas |
| Sānu mala, bīde | \\(c_2 < 1.5 \cdot c_1\\) | Nestspēju samazina ar \\(A_{c,V}/A^0_{c,V}\\) un \\(\psi_{s,V}\\) |
| Elementa biezums, bīde | \\(h < 1.5 \cdot c_1\\) | Nestspēju samazina ar \\(A_{c,V}/A^0_{c,V}\\), daļēji atgūst ar \\(\psi_{h,V}\\) |
| Solis grupā pie malas | \\(s_{min} \ge 4 \cdot d_{nom}\\) | Nav pieļaujams (7.2.2.5(4)) |

*\\(c_{cr,N} = 1.5 \cdot h_{ef}\\) ir standarta norādītā pieredzes vērtība; noteicošā ir ETA vērtība. Absolūtos minimumus \\(c_{min}\\), \\(s_{min}\\) un \\(h_{min}\\) vienmēr ņem no ETA.*

---

## Stiepe (7.2.1)

| Pārbaude | Kam | Punkts |
| :--- | :--- | :---: |
| Tērauds \\(N_{Rk,s}\\) | visvairāk slogotajam enkuram | 7.2.1.3 |
| Betona konuss \\(N_{Rk,c}\\) | grupai | 7.2.1.4 |
| Izraušana \\(N_{Rk,p}\\) | visvairāk slogotajam enkuram | 7.2.1.5 |
| Šķelšanās \\(N_{Rk,sp}\\) | grupai | 7.2.1.7 |
| Sānu izsišana \\(N_{Rk,cb}\\), ja \\(c \le 0.5 h_{ef}\\) | grupai | 7.2.1.8 |

**Betona konuss:**

\\[N_{Rk,c} = N^0_{Rk,c} \cdot \frac{A_{c,N}}{A^0_{c,N}} \cdot \psi_{s,N} \cdot \psi_{re,N} \cdot \psi_{ec,N} \cdot \psi_{M,N}\\]

\\[N^0_{Rk,c} = k_1 \cdot \sqrt{f_{ck}} \cdot h_{ef}^{1.5}, \qquad A^0_{c,N} = (3 h_{ef})^2, \qquad \psi_{s,N} = 0.7 + 0.3 \cdot \frac{c}{c_{cr,N}} \le 1\\]

| Orientējošais \\(k_1\\) | Saplaisājis betons | Nesaplaisājis betons |
| :--- | :---: | :---: |
| Iebetonētas galviņtapas | 8.9 | 12.7 |
| Pēcuzstādāmi enkuri | 7.7 | 11.0 |

**Izraušana (galviņas spiediens):** \\(N_{Rk,p} = k_2 \cdot A_h \cdot f_{ck}\\), kur \\(k_2 = 7.5\\) saplaisājušam un \\(10.5\\) nesaplaisājušam betonam, bet \\(A_h = \frac{\pi}{4}(d_h^2 - d_a^2)\\).

**Šķelšanos** var nepārbaudīt, ja konusu un izraušanu rēķina saplaisājušam betonam un stiegrojums uzņem šķelšanas spēku, ierobežojot plaisas līdz 0.3 mm. Iebetonētām galviņtapām šim stiegrojumam vajag \\(\sum A_{s,re} = 0.5 \cdot \sum N_{Ed} \cdot \gamma_{Ms,re} / f_{yk,re}\\) (7.2.1.7(2)).

---

## Bīde (7.2.2)

| Pārbaude | Kam | Punkts |
| :--- | :--- | :---: |
| Tērauds bez spēka pleca vai ar to | visvairāk slogotajam enkuram | 7.2.2.3 |
| Betona izcelšana aizmugurē (*pry-out*) | grupai | 7.2.2.4 |
| Malas lūzums, katrai malai atsevišķi | malai tuvākajiem enkuriem | 7.2.2.5 |

**Tērauds bez spēka pleca:** \\(V^0_{Rk,s} = k_6 \cdot A_s \cdot f_{uk}\\), kur \\(k_6 = 0.6\\), ja \\(f_{uk} \le 500\text{ N/mm}^2\\), un \\(k_6 = 0.5\\), ja \\(500 < f_{uk} \le 1000\text{ N/mm}^2\\).

**Spēka plecu drīkst neņemt vērā** tikai tad, ja plāksne balstās tieši uz betona vai uz izlīdzinošās javas, kuras biezums ir \\(t_{grout} \le d/2\\) un stiprība vismaz tāda kā betonam un ne mazāka par 30 N/mm², un java ir zem visas plāksnes uz nelīdzenas betona virsmas (6.2.2.3(1)). Biezākai javai enkurs papildus strādā liecē:

\\[M_{Ed} = V_{Ed} \cdot \frac{l_a}{\alpha_M}, \qquad l_a = a_3 + e_1\\]

kur \\(e_1\\) ir attālums no spēka līdz betona virsmai, \\(a_3 = 0.5 d\\), \\(\alpha_M = 1\\) brīvi pagriezties spējīgai plāksnei un \\(\alpha_M = 2\\) pilnībā iespīlētai. Izņēmums javai līdz 40 mm (un ne vairāk par \\(5d\\)) nesaplaisājušā betonā bez stiepes un momenta ir 6.2.2.3(2).

**Izcelšana:** \\(V_{Rk,cp} = k_8 \cdot N_{Rk,c}\\), ar papildu stiegrojumu \\(0.75 \cdot k_8 \cdot N_{Rk,c}\\).

**Malas lūzums** spēkam perpendikulāri malai:

\\[V_{Rk,c} = V^0_{Rk,c} \cdot \frac{A_{c,V}}{A^0_{c,V}} \cdot \psi_{s,V} \cdot \psi_{h,V} \cdot \psi_{ec,V} \cdot \psi_{\alpha,V} \cdot \psi_{re,V}, \qquad A^0_{c,V} = 4.5 \cdot c_1^2\\]

\\[V^0_{Rk,c} = k_9 \cdot d_{nom}^{\alpha} \cdot l_f^{\beta} \cdot \sqrt{f_{ck}} \cdot c_1^{1.5}, \qquad \alpha = 0.1 \left(\frac{l_f}{c_1}\right)^{0.5}, \qquad \beta = 0.1 \left(\frac{d_{nom}}{c_1}\right)^{0.2}\\]

kur \\(k_9 = 1.7\\) saplaisājušam un \\(2.4\\) nesaplaisājušam betonam, \\(l_f = h_{ef} \le 12 d_{nom}\\) (ja \\(d_{nom} \le 24\\) mm).

> **Piemērs (viena galviņtapa pie malas):**
> \\(d = 22\\) mm, \\(h_{ef} = 150\\) mm, C30/37, saplaisājis betons, citas malas tālu, elementa biezums \\(h \ge 1.5 c_1\\), bez papildu stiegrojuma. Tikai betona konuss un malas lūzums; tērauds, izraušana, šķelšanās, izsišana un izcelšana jāpārbauda atsevišķi.

| Malas attālums \\(c_1\\) (mm) | 50 | 75 | 100 | 150 | 200 | 300 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Konuss stiepē \\(N_{Rd,c}\\) (kN) | 28.0 | 31.8 | 35.9 | 44.8 | 54.5 | 59.7 |
| Malas lūzums bīdē \\(V_{Rd,c}\\) (kN) | 5.7 | 9.2 | 13.1 | 21.9 | 31.7 | 54.0 |

Tabula parāda galveno: **bīde pret malu pie maziem attālumiem gandrīz vienmēr prasa papildu stiegrojumu.** Lielāks enkura diametrs vai garums te palīdz maz.

---

## Papildu stiegrojums

Ja betons viens pats spēku neuzņem, **visu** spēku (ne tikai trūkstošo daļu) uzņem ar papildu stiegrojumu. Tad konusu vai malas lūzumu vairs nepārbauda (7.2.1.2(1), 7.2.2.2(1)), bet pārējās pārbaudes paliek.

| Prasība | Stiepei | Bīdei pret malu |
| :--- | :--- | :--- |
| Stieņi | rievoti, \\(\phi \le 16\\) mm, \\(f_{yk} \le 600\text{ N/mm}^2\\) | tāpat |
| Forma | skavas vai cilpas simetriski ap enkuru | virsmas stieņi vai cilpas, kas aptver enkura kātu |
| Attālums no enkura | \\(\le 0.75 \cdot h_{ef}\\) | \\(\le 0.75 \cdot c_1\\) (virsmas stieņiem) |
| Garums \\(l_1\\) lūzuma ķermenī | \\(\ge 4\phi\\) ar liekumu, \\(\ge 10\phi\\) taisnam | tāpat (virsmas stieņiem) |
| Ārpus lūzuma ķermeņa | \\(l_{bd}\\) pēc LVS EN 1992-1-1 | tāpat, un pārlaidums ar elementa stiegrojumu |

**Stieņa tērauds:** \\(N_{Rd,re} = \sum A_{s,re} \cdot f_{yk,re} / \gamma_{Ms,re}\\).

**Enkurojums lūzuma ķermenī:**

\\[N^0_{Rd,a} = \frac{l_1 \cdot \pi \cdot \phi \cdot f_{bd}}{\alpha_1 \cdot \alpha_2} \le A_{s,re} \cdot \frac{f_{yk,re}}{\gamma_{Ms,re}}\\]

**Bīdes stiegrojuma spēks** ir lielāks par bīdes spēku, jo stienis ir zemāk par spēka līniju (6.4.3):

\\[N_{Ed,re} = \left(\frac{e_s}{z} + 1\right) \cdot V_{Ed}, \qquad z \approx 0.85 \cdot d, \quad d \le \min(2 h_{ef};\ 2 c_1)\\]

kur \\(e_s\\) ir attālums no stiegrojuma ass līdz bīdes spēkam.

- **Cilpām ap enkura kātu** tērauda nestspēju reizina ar \\(k_{10} = 0.5\\), toties enkurojumu lūzuma ķermenī nepārbauda (7.2.2.6). Cilpai jāpieskaras kātam un jābūt pēc iespējas tuvāk plāksnei.
- **Virsmas stieņu un cilpu nestspējas nesummē**, ja nav pārbaudīta deformāciju saderība (7.2.2.6.1).
- **Gar malu vajag arī garenstieni**, kas uzņem spiesto atgāžņu (45°) šķērsspēku.

---

## Stiepe kopā ar bīdi (7.2.3)

| Sabrukuma veids | Nosacījums |
| :--- | :---: |
| Tērauds (bez spēka pleca) | \\(\left(\dfrac{N_{Ed}}{N_{Rd,s}}\right)^2 + \left(\dfrac{V_{Ed}}{V_{Rd,s}}\right)^2 \le 1\\) |
| Betons, 1. variants | \\(\left(\dfrac{N_{Ed}}{N_{Rd,i}}\right)^{1.5} + \left(\dfrac{V_{Ed}}{V_{Rd,i}}\right)^{1.5} \le 1\\) |
| Betons, 2. variants | \\(\dfrac{N_{Ed}}{N_{Rd,i}} + \dfrac{V_{Ed}}{V_{Rd,i}} \le 1.2\\) |

Betonam pietiek ar vienu no abiem variantiem. Katrai attiecībai ņem lielāko no visiem betona sabrukuma veidiem, un katrai atsevišķi jābūt \\(\le 1\\).

> **Svarīgi:** Ja papildu stiegrojums ir **tikai stiepei vai tikai bīdei**, kāpinātājs ir \\(k_{11}\\) no ETA, bet, ja tā nav, \\(k_{11} = 2/3\\) (7.2.3.2(2)). Tas ir daudz stingrāk par 1.5: pie 50 % stiepes bīdei paliek tikai apmēram 23 %. Tāpēc stiegrojumu bieži izdevīgāk paredzēt abiem virzieniem.

---

## Konstruēšanas pārbaudes saraksts

- **Vieta starp stiegrām.** Tapas un enkurus uzzīmē kopā ar garenstieņiem un skavām patiesos izmēros. Biežākā kļūda ir tapa, kas trāpa kolonnas stūra stienī.
- **Skavas pie detaļas.** Kolonnās skavas sabiezina enkuru garumā un pie iebetonētām detaļām, papildus parastajam [skavu solim](02-prasibas.md#maksimālais-attālums-starp-stiegrām-aptveru-solis).
- **Enkurskrūves no rievota stieņa**, kas spēku nodod kolonnas garenstiegrojumam, projektē kā pārlaidumu pēc LVS EN 1992-1-1 8.7 un ražotāja ETA. Pārlaiduma garumam jāietilpst kolonnā.
- **Metināšana pie iebetonētas plāksnes** sakarsē tapas un betonu. Lielām šuvēm uzdod secību un pārtraukumus.
- **Montāžas pielaide.** Plāksni paredz lielāku par piemetināmo detaļu, lai šuve ietilptu arī pie nobīdes, un nobīdi ieskaita ekscentricitātē.
- **Korozija.** Ārā un sālī plāksnei un redzamajām daļām uzdod aizsardzību vai nerūsējošu tēraudu, bet tapu galvām nodrošina betona aizsargslāni.
- **Rasējumā norāda** detaļas marku, \\(h_{ef}\\), minimālo malas attālumu, papildu stiegrojumu ar pozīcijām un prasību to nepārvietot betonēšanas laikā.
