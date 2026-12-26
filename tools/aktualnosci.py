"""Aktualności: og-grafiki + HTML listy i artykułów z listy ART."""
import os, sys, json, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from PIL import Image, ImageDraw
import graphics as G
OG = os.path.join(ROOT, 'public/og/aktualnosci'); os.makedirs(OG, exist_ok=True)
SEC = os.path.join(ROOT, 'src/sections/aktualnosci'); os.makedirs(SEC, exist_ok=True)

ART = [{
 'slug': 'nocne-linie-81-84', 'date': '2026-12-23', 'tag': 'Miasto',
 'title': 'Zawiesili „do odwołania”. Nie wróciły',
 'lead': 'Weekendowe linie nocne 81, 82, 83 i 84 stanęły w marcu 2020 roku. Dziś w nocy jeździ tylko 80, wzdłuż trasy tramwaju.',
 'body': [
  '20 marca 2020 roku zawieszono w Częstochowie weekendowe linie nocne 81, 82, 83 i 84. Miało to być „do odwołania”, na czas pandemii.',
  'Pandemia minęła, a linie nie wróciły. Według rozkładu na grudzień 2026 w nocy jeździ jedna linia: 80, wzdłuż trasy tramwaju.',
  'Kto mieszka poza tą trasą, ten po północy ma do wyboru taksówkę albo spacer. Dotyczy to studentów, osób pracujących na nocki i każdego, kto wraca późno z pociągu.',
  ('a', 'Pytanie do wszystkich kandydatów na prezydenta: kiedy wrócą linie 81–84?'),
 ],
 'src': [('czestochowskie24.pl: zawieszenie weekendowych linii nocnych (marzec 2020)', None), ('Rozkład jazdy MPK Częstochowa, grudzień 2026', None)],
}, {
 'slug': 'czarzasty-przeprasza', 'date': '2026-12-22', 'tag': 'Wybory',
 'title': 'Czarzasty przyjechał przeprosić. Tylko za co?',
 'lead': 'Przeprosiny za utratę władzy, a potem „nowa twarz”: lider PPS, senator od 2019 roku i wieloletni dyrektor miejskiego szpitala.',
 'body': [
  '„Przepraszam za wszystko to, co się zdarzyło i doprowadziło do tego, że Lewica straciła władzę” (cytat za Dziennikiem Zachodnim).',
  'Nie za to, co działo się w mieście. Za to, że Lewica straciła władzę.',
  'Przyznał jeszcze, że był kiedyś „bucem”, zarozumiałym i pewnym siebie. A potem pokazał „nową twarz”.',
  ('h', 'Kto to jest?'),
  'Wojciech Konieczny. Jeden z liderów Polskiej Partii Socjalistycznej. Senator Lewicy od 2019 roku. Od 2013 roku przez ponad 10 lat dyrektor Miejskiego Szpitala Zespolonego, czyli miejskiego szpitala za rządów Matyjaszczyka.',
  'Na listach Lewicy do rady jest też Łukasz Kot, były wiceprezydent.',
  'Pierwsze słowa kandydata w kampanii nie były skierowane do mieszkańców, tylko do tych, którzy doprowadzili do referendum: „Główny inicjator tego referendum już się z tego wycofuje”.',
  '97% głosujących powiedziało „dość”. Lewica odpowiada partią socjalistyczną, marszałkiem z Warszawy i znanymi nazwiskami na listach.',
  ('a', 'Tak wygląda „nowe otwarcie”. Ocenicie sami 24 stycznia.'),
 ],
 'src': [('Dziennik Zachodni i Nasze Miasto: wizyta Włodzimierza Czarzastego i przedstawienie kandydata Lewicy (22.12.2026)', None), ('Interia: wyniki referendum, 97% za odwołaniem', 'https://wydarzenia.interia.pl/slaskie/news-wybrano-komisarza-czestochowy-jest-decyzja-premiera,nId,23569241')],
}, {
 'slug': 'zostac-czy-wyjechac', 'date': '2026-12-22', 'tag': 'Młodzi',
 'title': 'Zostać czy wyjechać? Policzyłem',
 'lead': 'W Krakowie zarobisz na rękę o 1 391 zł więcej niż w Częstochowie. Po opłaceniu najmu zostaje tylko 283 zł więcej.',
 'body': [
  'W Krakowie zarobisz na rękę o 1 391 zł więcej niż w Częstochowie. Po opłaceniu najmu zostanie Ci tylko 283 zł więcej.',
  'Policzyłem to na medianach pensji z GUS i średnich czynszach z ogłoszeń. Po opłaceniu najmu zostaje: w Częstochowie 3 080 zł, w Krakowie 3 363 zł, a w Katowicach 3 438 zł. W Katowicach zostaje więc nawet więcej niż w Krakowie.',
  ('h', 'Nie tylko pensje'),
  'Czyli młodzi nie wyjeżdżają stąd tylko dla pieniędzy. Wyjeżdżają po pracę z perspektywami, ludzi i życie po 18:00. Tego Częstochowie brakuje bardziej niż wyższych pensji.',
  ('a', 'Co by Cię tu zatrzymało?'),
 ],
 'src': [('GUS: mediany wynagrodzeń, czerwiec 2026 (Częstochowa ok. 5 136 zł netto, Kraków 6 527 zł, Katowice ok. 5 838 zł)', None), ('Otodom: średnie czynsze najmu, grudzień 2026 (Częstochowa 2 056 zł, Kraków 3 164 zł, Katowice 2 400 zł)', None), ('Wyliczenia własne', None)],
}, {
 'slug': '39-pensji-za-kawalerke', 'date': '2026-12-21', 'tag': 'Młodzi',
 'title': '39 pensji za kawalerkę',
 'lead': 'Tyle kosztuje kawalerka w Częstochowie, jeśli odkładasz całą wypłatę. Średni czynsz to 40% połowy pensji.',
 'body': [
  '39 pensji. Tyle kosztuje kawalerka w Częstochowie, jeśli odkładasz całą wypłatę i nie wydajesz ani złotówki na życie.',
  'Kawalerka kosztuje u nas średnio ok. 200 tys. zł. Połowa pracujących zarabia mniej niż ok. 5 136 zł na rękę. To ponad 3 lata pracy na sam zakup, a w praktyce dużo dłużej.',
  'Jeśli wynajmujesz, średni czynsz to 2 056 zł. To 40% takiej pensji, jeszcze przed prądem, jedzeniem i dojazdami.',
  ('a', 'Mieszkanie na start to dla mnie jeden z najważniejszych tematów przed 24 stycznia. Ile płacisz za najem? Napisz mi, zbieram te dane.'),
 ],
 'src': [('GUS: mediana wynagrodzeń w Częstochowie, czerwiec 2026 (7 050 zł brutto)', None), ('tabelaofert.pl: średnia cena kawalerki, czerwiec 2026 (199 999 zł)', None), ('Otodom: średni czynsz, 172 oferty (13.12.2026)', None), ('Wyliczenia własne', None)],
}, {
 'slug': 'tvp-3-lata', 'date': '2026-12-20', 'tag': 'Media',
 'title': 'Trzy lata od wyłączenia TVP Info',
 'lead': '20 grudnia 2023 roku zgasł sygnał TVP Info, a zamiast regionalnych TVP3 poleciała Dwójka. Według KRRiT kanał stracił ponad 70% widzów.',
 'body': [
  '20 grudnia 2023, przed południem. W TVP1 leci Agrobiznes. Nagle program się urywa, a na antenie pojawia się dawna redakcja informacyjna. Chwilę później obraz znika.',
  'Dzień wcześniej minister kultury odwołał zarządy TVP, Polskiego Radia i PAP. 20 grudnia o 11:18 zgasł sygnał TVP Info. Zamiast regionalnych TVP3, także tej, którą oglądamy w Częstochowie, poleciała Dwójka. TVP Info wróciło po 9 dniach.',
  'Mijają 3 lata. Według KRRiT do końca 2024 roku TVP Info straciło ponad 70% widzów.',
  ('a', 'Media publiczne miały być dla wszystkich. Są?'),
 ],
 'src': [('Krajowa Rada Radiofonii i Telewizji: dane o oglądalności TVP Info za 2024 rok', None)],
}, {
 'slug': 'odpolitycznienie-rad-nadzorczych', 'date': '2026-12-19', 'tag': 'Miasto',
 'title': '„Odpolitycznienie” według komisarza',
 'lead': 'Rady nadzorcze spółek miejskich będą mniejsze: 22 miejsca zamiast 35. Ale w MPK byłego wiceprezydenta zastąpił polityk Platformy z innego miasta.',
 'body': [
  'Urząd Miasta pisze, że celem zmian w spółkach miejskich jest „odpolitycznienie ich organów”. Sprawdziłem, kto trafił do rad nadzorczych.',
  'Najpierw uczciwie: komisarz zmniejsza rady nadzorcze. W siedmiu spółkach z 35 miejsc zostaną 22, a według jego wyliczeń da to ok. 814 tys. zł oszczędności rocznie. To dobra decyzja i mówię to wprost.',
  ('h', 'Jednego polityka zastąpił drugi'),
  'Ale 9 grudnia w radzie nadzorczej MPK byłego wiceprezydenta Łukasza Kota zastąpił Bartosz Karcz. To przewodniczący Rady Miejskiej w Świętochłowicach, który w 2024 roku startował tam na prezydenta z ramienia Platformy. Wcześniej zasiadał w radzie nadzorczej Hali Sportowej Częstochowa.',
  'Czyli jednego polityka zastąpił drugi, tym razem z Platformy i z innego miasta. Trudno to nazwać odpolitycznieniem.',
  ('a', 'Proponuję prostą zasadę: jawny nabór do rad nadzorczych i jasne kryteria zamiast legitymacji partyjnej. Każdy kandydat na prezydenta powinien to obiecać przed 24 stycznia.'),
 ],
 'src': [('Życie Częstochowy, wCzestochowie.pl, portalsamorzadowy.pl, swiony.pl', None), ('BIP Urzędu Miasta Świętochłowice', None), ('Kot wyleciał z rady MPK. I nie on jeden (wpis z 10 grudnia)', '/aktualnosci/czystka-w-radach-spolek-miejskich/')],
}, {
 'slug': 'stadion-na-kredyt', 'date': '2026-12-18', 'tag': 'Wybory',
 'title': 'Stadion na kredyt? Kto za niego zapłaci',
 'lead': 'Stadion dla Rakowa obiecuje każdy kandydat. W budżecie na 2027 są 2 mln zł na dokumentację, a koszt to 335–500 mln zł.',
 'body': [
  'Stadion dla Rakowa obiecuje każdy kandydat. Mało kto mówi, kto za niego zapłaci.',
  'W projekcie budżetu na 2027 rok są na stadion 2 mln zł, tylko na dokumentację. Według studium wykonalności z 2024 roku stadion na Elanexie z zagospodarowaniem terenu ma kosztować ok. 335 mln zł. W mediach pojawia się nawet 500 mln zł.',
  ('h', 'Kredyty i obligacje'),
  'Komisarz Łukasz Pabiś, dziś kandydat KO na prezydenta, przy prezentacji budżetu powiedział wprost, że bez instrumentów dłużnych się nie obejdzie: „kredyty”, a być może miejskie obligacje. Zapowiedział też, że najpierw przez dwa lata trzeba ustabilizować budżet.',
  'Dług miasta ma na koniec 2027 roku wynieść 1,15 mld zł. Jeśli stadion powstanie w całości na kredyt, to według mojego wyliczenia dług wzrośnie o 30–40%.',
  ('h', 'Trzy pytania'),
  'Chcę stadionu w Częstochowie. Raków na to zasługuje. Ale przed 24 stycznia każdy kandydat, nie tylko Pabiś, powinien odpowiedzieć na trzy pytania.',
  ('a', 'Ile, skąd i na ile lat długu?'),
 ],
 'src': [('Radio Jura i czestochowskie24.pl: prezentacja projektu budżetu 2027 (kredyty, obligacje, stabilizacja finansów)', None),
         ('Życie Częstochowy: studium wykonalności z 2024 r., ok. 335 mln zł', None),
         ('gol24: szacunek 500 mln zł', None),
         ('Wyliczenie własne: 335–500 mln zł wobec 1,15 mld zł długu na koniec 2027 r.', None),
         ('Mówi, że stadion powstanie. W Sejmie głosowała przeciw (wpis z 10 grudnia)', '/aktualnosci/leszczyna-stadion-rakowa/')],
}, {
 'slug': 'komisarz-i-kandydat', 'date': '2026-12-17', 'tag': 'Wybory',
 'title': 'Zawodnik i sędzia w jednej osobie',
 'lead': 'Komisarz Pabiś dopisuje do budżetu 9,6 mln zł na teatr, a pięć dni później jako kandydat chwali się, że je „wygospodarował”.',
 'body': [
  'Wyobraź sobie mecz, w którym jeden z zawodników jest też sędzią. Tak wygląda teraz Częstochowa.',
  'Od 5 listopada Łukasz Pabiś jest komisarzem miasta. Wyznaczył go premier. Ma w rękach władzę prezydenta i całej rady miasta naraz. Sam ustalił podatki na 2027 rok. Sam wprowadził opłatę miejscową. Sam napisał budżet na 2,37 mld zł. Nikt nie może zgłosić poprawki ani zagłosować przeciw, bo rady nie ma.',
  ('h', 'Pięć dni'),
  '10 grudnia komisarz dopisuje do budżetu nowe wydatki: 9,6 mln zł na teatr, 2 mln zł na plac zabaw w parku Lisiniec, wodny plac zabaw, punkt urzędu w Galerii Jurajskiej. Wydatki miasta rosną łącznie o 6,1 mln zł.',
  '15 grudnia ogłasza, że jest kandydatem KO na prezydenta. Na tej samej konferencji wylicza, co „jako komisarzowi udało się wygospodarować w budżecie”.',
  'Pięć dni. Najpierw jako urzędnik wpisuje teatr do budżetu, a potem jako kandydat mówi, że udało mu się „wygospodarować” na niego pieniądze.',
  'Pozostali kandydaci mogą obiecywać. On może obiecać i od razu wpisać to do budżetu miasta, którego nikt poza nim nie zatwierdza.',
  ('h', 'Apel'),
  'Nie twierdzę, że to nielegalne. Przepisy tego nie zabraniają. Pytam o uczciwość. Mieszkańcy zrobili referendum, żeby o mieście znowu decydowali ludzie wybrani w wyborach, a nie jedna osoba z nominacji.',
  ('a', 'Panie komisarzu, do 24 stycznia żadnych nowych wydatków dopisywanych w trakcie własnej kampanii. Niech o nowych pomysłach zdecyduje rada, którą wybierzemy.'),
  'PS. Zanim Łukasz Pabiś został wiceprezydentem, był dyrektorem biura poselskiego Izabeli Leszczyny. Tej samej, która 4 grudnia głosowała w Sejmie przeciw 10 mln zł na stadion Rakowa.',
 ],
 'src': [('Polsat News, PAP, Gazeta Regionalna, RMF24, naszemiasto.pl: autopoprawka do projektu budżetu (10.12.2026) i konferencja kandydata (15.12.2026)', None),
         ('Interia: Łukasz Pabiś komisarzem Częstochowy, nominacja 5 listopada', 'https://wydarzenia.interia.pl/slaskie/news-wybrano-komisarza-czestochowy-jest-decyzja-premiera,nId,23569241'),
         ('xyz.pl: Pabiś w latach 2007–2019 asystentem, potem dyrektorem biura posłanki Leszczyny', 'https://xyz.pl/dzieje-sie/premier-donald-tusk-powolal-komisarza-czestochowy-to-wiceprezydent-miasta-2855'),
         ('Mówi, że stadion powstanie. W Sejmie głosowała przeciw (wpis z 10 grudnia)', '/aktualnosci/leszczyna-stadion-rakowa/')],
}, {
 'slug': 'budzet-2027-zero-radnych', 'date': '2026-12-15', 'tag': 'Miasto',
 'title': '2,4 miliarda złotych. Zero radnych',
 'lead': 'Budżet Częstochowy na 2027 rok uchwali jedna osoba. Ale nowa rada, wybrana 24 stycznia, będzie mogła go zmienić.',
 'body': [
  'Tyle wyda Częstochowa w 2027 roku. Według projektu budżetu dochody to ponad 2 mld 318 mln zł, a wydatki blisko 2 mld 367 mln zł.',
  'Zwykle nad takim budżetem pracuje 25 radnych. Są komisje, poprawki, spory, głosowanie. Każdy mieszkaniec wie, do kogo z tym pójść.',
  'Tym razem nie ma nikogo. Rada została odwołana w referendum, więc budżet przygotowuje i uchwala jedna osoba: komisarz. Sam mówi to wprost: „Muszę podjąć tę decyzję jednoosobowo.”',
  'I ma rację, takie jest prawo. Jeśli komisarz nie uchwali budżetu do 31 stycznia, zrobi to Regionalna Izba Obrachunkowa. Nie mam do niego pretensji o to, że podpisze.',
  ('h', 'Ten budżet da się zmienić'),
  'Zrobi to nowa rada miasta, wybrana 24 stycznia. Pod warunkiem, że będą w niej ludzie, którym zależy na każdej złotówce, a nie na kolejnej kadencji.',
  ('q', 'Nie wygraliśmy referendum po to, żeby o pieniądzach miasta znowu decydowano bez mieszkańców. Styczeń to nasza druga szansa.'),
  ('a', 'Na co Ty w pierwszej kolejności wydałbyś pieniądze miasta w 2027? Napisz w komentarzu pod postem.'),
 ],
 'src': [('Projekt budżetu Częstochowy na 2027 r.; naszemiasto.pl', None),
         ('Radio Jura: projekt budżetu miasta na 2027 już po pierwszym czytaniu', 'https://www.radiojura.pl/projekt-budzetu-miasta-na-2027-juz-po-pierwszym-czytaniu-co-z-zadluzeniem.html')],
}, {
 'slug': '13-grudnia-1981', 'date': '2026-12-13', 'tag': 'Pamięć',
 'title': '13.12.1981. 45 lat temu',
 'lead': 'Ponad 9700 internowanych, 56 ofiar śmiertelnych według IPN, 586 dni stanu wojennego.',
 'body': [
  'Ponad 9700 internowanych. 56 ofiar śmiertelnych według IPN. 586 dni stanu wojennego.',
  'Mam 21 lat i w tym roku mogłem bez strachu zbierać podpisy i odwołać władzę miasta. Ktoś za tę wolność zapłacił.',
  ('a', '13 grudnia zapal świecę w oknie.'),
 ],
 'src': [('Instytut Pamięci Narodowej: liczba internowanych (10 132 decyzje wobec 9736 osób), szacunek ofiar z 2006 r., czas trwania stanu wojennego', None)],
}, {
 'slug': 'pierwszy-raz-przy-urnie', 'date': '2026-12-12', 'tag': 'Wybory',
 'title': 'Pierwszy raz przy urnie? Ten wpis jest dla Ciebie',
 'lead': '24 stycznia, 7:00–21:00. Kto może głosować, co zabrać, ile kart dostaniesz i co, jeśli studiujesz w innym mieście. Bez agitacji.',
 'body': [
  '24 stycznia Częstochowa wybiera nowego prezydenta i radę miasta. Dla wielu osób z mojego pokolenia to będą pierwsze wybory w życiu. I nikt nie tłumaczy, jak to wygląda. Więc tłumaczę ja. Bez agitacji, bez nazwisk, same konkrety.',
  ('h', 'Czy możesz głosować?'),
  'Tak, jeśli najpóźniej 24 stycznia kończysz 18 lat i jesteś w rejestrze wyborców w Częstochowie. Mieszkasz tu bez meldunku? Złóż w Urzędzie Miasta wniosek o wpisanie do rejestru wyborców. Kalendarz wyborczy nie podaje na to terminu, więc zrób to jak najszybciej.',
  ('h', 'Gdzie i kiedy?'),
  'Niedziela, 24 stycznia, od 7:00 do 21:00. Lista lokali ma być podana najpóźniej 25 grudnia. Swój lokal sprawdzisz na wybory.gov.pl albo na stronie Urzędu Miasta.',
  ('h', 'Co zabrać i jak głosować?'),
  'Dowód osobisty albo inny dokument ze zdjęciem, może być mObywatel. Dostaniesz dwie karty: na prezydenta i do rady. Na karcie na prezydenta stawiasz jeden X przy jednym kandydacie. Na karcie do rady jeden X przy jednym kandydacie z jednej listy. Więcej krzyżyków na karcie oznacza głos nieważny.',
  ('h', 'Studiujesz w innym mieście?'),
  'Głosowanie korespondencyjne i przez pełnomocnika przysługuje tylko osobom z niepełnosprawnością i 60+. Pozostali głosują osobiście, więc zaplanuj przyjazd do domu na ten weekend.',
  'Ile osób z naszego rocznika pójdzie głosować, tyle będziemy się liczyć w tym mieście. Na kogo, to Twoja sprawa. Ważne, żebyś poszedł.',
  ('a', 'Wyślij ten wpis komuś, kto głosuje pierwszy raz.'),
 ],
 'src': [('Rozporządzenie Prezesa Rady Ministrów, Dz.U. 2026 poz. 1524 (kalendarz wyborczy)', 'https://dziennikustaw.gov.pl/DU/2026/1524'),
         ('Państwowa Komisja Wyborcza', 'https://wybory.gov.pl/')],
}, {
 'slug': 'codziennie-znika-6-osob', 'date': '2026-12-11', 'tag': 'Miasto',
 'title': 'Codziennie z Częstochowy znika 6 osób',
 'lead': 'W 2025 roku ubyło nas 2176. Od 2002 roku prawie 50 tysięcy. Ile osób z Twojego rocznika nadal tu mieszka?',
 'body': [
  'Nie dosłownie. Ale według GUS w 2025 roku ubyło nas 2176. To prawie 6 osób dziennie, ponad 40 tygodniowo.',
  'W 2002 roku było nas ponad 250 tysięcy. Dziś jest 201 tysięcy. Prawie 50 tysięcy ludzi mniej, tyle co spore miasto powiatowe.',
  ('h', 'Nie uciekają od miasta'),
  'Mam 21 lat i znam to z bliska. Wielu moich znajomych z rocznika mieszka dziś w Krakowie, Wrocławiu albo za granicą. Nikt z nich nie wyjechał, bo nie lubił Częstochowy. Wyjechali, bo tam była praca, mieszkanie na start i poczucie, że coś się dzieje.',
  'Wiem, że według badania GUS faktycznie mieszka tu więcej osób, niż jest zameldowanych, ok. 225 tysięcy. Ale kierunek jest jeden i trwa od ponad dwudziestu lat.',
  'W kampanii będzie dużo o tym, kto kogo odwołał i kto gdzie zasiadał. To ważne. Ale jeśli nowe władze nie zatrzymają młodych w mieście, za dziesięć lat nie będzie komu tu rządzić.',
  ('q', 'Ja zostałem. I chcę, żeby za kilka lat zostawało nas więcej.'),
  ('a', 'Ile osób z Twojego rocznika nadal mieszka w Częstochowie?'),
 ],
 'src': [('GUS, Bank Danych Lokalnych: ludność Częstochowy, stan na 1.01.2026 (201 439) i 1.01.2025 (203 615); 2002: 250 862', 'https://bdl.stat.gov.pl/')],
}, {
 'slug': 'leszczyna-stadion-rakowa', 'date': '2026-12-10', 'tag': 'Miasto',
 'title': 'Mówi, że stadion powstanie. W Sejmie głosowała przeciw',
 'lead': 'Izabela Leszczyna zapowiada stadion Rakowa. Sześć dni wcześniej głosowała przeciw 10 mln zł z budżetu państwa na jego projekt.',
 'body': [
  'Posłanka Leszczyna 10 grudnia: „Stadion Rakowa powstanie”. Posłanka Leszczyna 4 grudnia w Sejmie: przeciw 10 mln zł na ten stadion.',
  ('h', 'Poprawka nr 50'),
  'Do budżetu państwa na 2027 rok trafiła poprawka nr 50: 10 mln zł na prace przygotowawcze i projektowe nowego stadionu Rakowa. Sejm ją odrzucił, 181 za, 231 przeciw. Cały klub KO, 153 posłów, był przeciw. Wśród nich Izabela Leszczyna, posłanka z naszego okręgu. Protokół głosowania nr 64 jest na stronie Sejmu, każdy może sprawdzić.',
  ('h', 'Kto zabezpieczył pieniądze na 2027?'),
  'Sześć dni później ta sama posłanka ogłasza, że pieniądze na 2027 są „zabezpieczone w budżecie miasta” dzięki komisarzowi. Tyle że kwotę na projekt stadionu w 2027 roku zapisała rada miasta jeszcze w sierpniu, jednogłośnie. Nie komisarz.',
  'Komisarza wyznaczył premier, żeby poprowadził miasto do wyborów 24 stycznia. Nie po to, żeby posłowie partii rządzącej przypisywali mu zasługi w kampanii.',
  ('a', 'W Warszawie przeciw, w Częstochowie po oklaski. Zapamiętajcie to do stycznia.'),
 ],
 'src': [('Sejm RP, 71. posiedzenie, głosowanie nr 64 (4.12.2026), protokół imienny', 'https://api.sejm.gov.pl/sejm/term10/votings/71/64/pdf'),
         ('Druk nr 3387-A: poprawki do ustawy budżetowej na 2027 rok', 'https://api.sejm.gov.pl/sejm/term10/prints/3387-A/3387-A.pdf'),
         ('Dziennik Zachodni: Raków Częstochowa przegrał w Sejmie', 'https://dziennikzachodni.pl/rakow-czestochowa-przegral-w-sejmie-stawka-byly-duze-pieniadze-na-budowe-stadionu/ar/c2p2-29584465'),
         ('ESKA: rada miasta jednogłośnie za pieniędzmi na projekt stadionu', 'https://www.eska.pl/news/sport/nowy-stadion-rakowa-kiedy-pierwszy-mecz-aa-E26b-EaEZ-SuMi.html')],
}, {
 'slug': 'czystka-w-radach-spolek-miejskich', 'date': '2026-12-10', 'tag': 'Referendum',
 'title': 'Kot wyleciał z rady MPK. I nie on jeden',
 'lead': 'Osiem osób straciło miejsca w radach nadzorczych pięciu spółek miejskich. Do tego sprawa odprawy w PWiK.',
 'body': [
  'Jak ustaliła miejska.pl, w radach nadzorczych miejskich spółek odbyła się duża czystka. Z MPK odchodzi Łukasz Kot, z Oczyszczalni „Warta” Paweł Konieczny i Paweł Musiał, z Sobreko Daniel Woch i Piotr Urbaniak. Mariusz Sikora traci miejsce w radzie ZGM-TBS, a Marek Spyra i Piotr Zawada w radzie CPK.',
  ('h', 'Osiem osób, pięć spółek'),
  'Łukasz Kot trafił do rady MPK 19 marca 2026 roku, jeszcze jako wiceprezydent. Według KRS był zastępcą przewodniczącego rady.',
  'Nikomu z wymienionych nie przypisuję zarzutów. Stracili miejsca w radach nadzorczych i tylko o tym jest ten wpis.',
  ('h', 'Odprawa w PWiK'),
  'Jest jeszcze sprawa Jarosława Marszałka. Rada nadzorcza PWiK odwołała go z zarządu, ale dopiero od 15 stycznia, czyli dzień po rocznicy jego zatrudnienia. Komisarz szacuje, że może mu to dać nawet ok. 200 tys. zł świadczeń.',
  'Te zmiany nie spadły z nieba. 25 października mieszkańcy powiedzieli „dość” i dopiero wtedy ruszyły porządki.',
  ('q', 'To nie jest łaska komisarza. To efekt 25 października. Bez referendum ci ludzie siedzieliby w radach do dziś.'),
 ],
 'src': [('miejska.pl: informacja o zmianach w radach nadzorczych (9.12.2026) i tekst „Marszałek odwołany. Pabiś zapowiada głębokie zmiany”', 'https://miejska.pl/'),
         ('Krajowy Rejestr Sądowy: skład rady nadzorczej MPK Częstochowa', 'https://ekrs.ms.gov.pl/')],
}, {
 'slug': 'odwolany-wciaz-w-zarzadzie-zmp', 'date': '2026-12-09', 'tag': 'Referendum',
 'title': 'Odwołany. A wciąż w zarządzie',
 'lead': 'Krzysztof Matyjaszczyk został odwołany w referendum, a nadal jest wiceprezesem Związku Miast Polskich. Wyjaśniam, jak to możliwe.',
 'body': [
  '25 października Częstochowa odwołała Krzysztofa Matyjaszczyka. Za odwołaniem głosowało 97% z blisko 52 tys. osób, które poszły do urn.',
  'Minęło ponad 40 dni, a on nadal jest wiceprezesem Związku Miast Polskich, czyli organizacji, która mówi w imieniu polskich miast.',
  ('h', 'Jak to możliwe?'),
  'Delegatem Częstochowy do ZMP zrobiła go imienną uchwałą rada miasta. Ta sama rada, którą mieszkańcy odwołali razem z nim. Uchwała nadal obowiązuje, a ZMP potwierdza, że funkcja nie wygasa automatycznie.',
  'Na posiedzenia zarządu nie przychodzi od lutego i nie pobiera diet. Ale tytuł zachował. Odebrać mu go może dopiero Zgromadzenie Ogólne ZMP w maju 2027 r. Najbliższe posiedzenie zarządu odbywa się 11 grudnia w Poznaniu.',
  'Prokuratura postawiła mu zarzuty korupcyjne. On się do nich nie przyznaje, a rozstrzygnie to sąd. Tylko że tu nie chodzi o wyrok. Chodzi o to, czy głos mieszkańców coś znaczy.',
  ('q', 'Referendum to nie sondaż. Skoro miasto kogoś odwołało, ten ktoś nie może dalej podpisywać się jego nazwą.'),
  ('a', 'Kto Twoim zdaniem powinien teraz reprezentować Częstochowę w ZMP? Napisz w komentarzu pod postem na Facebooku albo wyślij mi wiadomość.'),
 ],
 'src': [('RMF24 / PAP, 3.12.2026: Odwołano go w referendum, ma zarzuty korupcyjne. Nadal jest wiceprezesem ZMP', 'https://www.rmf24.pl/zdrowie/news-odwolano-go-w-referendum-ma-zarzuty-korupcyjne-nadal-jest-wi,nIdn,1028866'),
         ('Super Express: wyniki referendum w Częstochowie (97% za odwołaniem, blisko 52 tys. głosujących)', 'https://www.se.pl/slask/prezydent-czestochowy-przerywa-milczenie-po-odwolaniu-mowi-o-klamstwach-i-hejcie-dawalem-z-siebie-wszystko-aa-naTm-mhTr-HBHS.html')],
}]

def base(W, H, gx, gy):
    im = Image.new('RGBA', (W, H), G.BG + (255,))
    G.glow(im, (gx, gy), int(W * 0.38), G.ACC, 110)
    d = ImageDraw.Draw(im)
    for x in range(0, W, 48): d.line((x, 0, x, H), fill=(18, 19, 22))
    for y in range(0, H, 48): d.line((0, y, W, y), fill=(18, 19, 22))
    return im

def og(name, kicker, title, sub):
    W, H = 1200, 630; im = base(W, H, 980, 220); d = ImageDraw.Draw(im); M = 72; tw = W - 2 * M
    d.text((M, 70), kicker, font=G.font(26, 'Medium', True), fill=G.ACC)
    f, lines, size = G.fit_title(d, title, tw, 3, 84, 50); y = 124
    for ln in lines: d.text((M, y), ln, font=f, fill=G.INK); y += int(size * 1.08)
    fs = G.font(28)
    for ln in G.wrap(d, sub, fs, tw)[:3]: d.text((M, y + 18), ln, font=fs, fill=G.MUTED); y += 38
    G.logo(d, (M, H - 104), 34)
    d.text((W - M - d.textlength('mikolajborawski.pl', font=G.font(22, 'Medium', True)), H - 96), 'mikolajborawski.pl', font=G.font(22, 'Medium', True), fill=G.MUTED)
    im.convert('RGB').save(os.path.join(OG, name + '.jpg'), quality=84, optimize=True, progressive=True)

MS = ['stycznia','lutego','marca','kwietnia','maja','czerwca','lipca','sierpnia','września','października','listopada','grudnia']
def pl(d): y, m, dd = map(int, d.split('-')); return f'{dd} {MS[m-1]} {y}'
e = html.escape
MONO = "font-family: 'JetBrains Mono', monospace; font-size: 13px"
BTN = "display: inline-flex; align-items: center; justify-content: center; min-height: 44px; padding: 0 18px; border-radius: 999px; text-decoration: none; font: inherit; font-weight: 600; cursor: pointer; border: 1px solid var(--line-strong); background: transparent; color: var(--ink)"

def share(url):
    u = 'https://mikolajborawski.pl' + url
    return (f'<div class="kp-share" style="display: flex; gap: 10px; flex-wrap: wrap">'
            f'<a href="https://www.facebook.com/sharer/sharer.php?u={u.replace(":", "%3A").replace("/", "%2F")}" target="_blank" rel="noopener" style="{BTN}" data-goatcounter-click="share-fb{url}">Udostępnij na Facebooku</a>'
            f'<button type="button" class="kp-copy" data-url="{u}" style="{BTN}" data-goatcounter-click="share-copy{url}">Kopiuj link</button></div>')

P = "margin: 0; font-size: 19px; line-height: 1.7"
for a in ART:
    url = f'/aktualnosci/{a["slug"]}/'
    og(a['slug'], f'~/aktualnosci · {pl(a["date"])}', a['title'], a['lead'])
    parts = []
    for b in a['body']:
        if isinstance(b, str): parts.append(f'<p style="{P}">{e(b)}</p>')
        elif b[0] == 'h': parts.append(f'<h2 style="margin: 12px 0 0; font-size: 30px; font-weight: 600; letter-spacing: -0.02em">{e(b[1])}</h2>')
        elif b[0] == 'q': parts.append(f'<blockquote style="margin: 8px 0; padding: 4px 0 4px 22px; border-left: 4px solid var(--accent)"><p style="margin: 0; font-size: 24px; line-height: 1.45; font-weight: 600">„{e(b[1])}”</p><p style="margin: 10px 0 0; {MONO}; color: var(--ink-muted)">Mikołaj Borawski</p></blockquote>')
        elif b[0] == 'a': parts.append(f'<p style="{P}; font-weight: 600; color: var(--accent)">{e(b[1])}</p>')
    src = ''.join((f'<li><a href="{u}" target="_blank" rel="noopener">{e(t)}</a></li>' if u else f'<li>{e(t)}</li>') for t, u in a['src'])
    body = '\n    '.join(parts)
    open(os.path.join(SEC, a['slug'] + '.html'), 'w').write(f'''<section id="artykul" style="padding: 40px 64px 96px; display: flex; flex-direction: column; gap: 22px; max-width: 860px">
    <a href="/aktualnosci/" style="{MONO}; color: var(--ink-muted); text-decoration: none">← aktualności</a>
    <p style="margin: 0; {MONO}; color: var(--accent)"><time datetime="{a["date"]}">{pl(a["date"])}</time> · {e(a["tag"])}</p>
    <h1 style="margin: 0 0 4px; font-weight: 600; font-size: 56px; line-height: 1.02; letter-spacing: -0.04em">{e(a["title"])}</h1>
    <p style="margin: 0; font-size: 21px; line-height: 1.55; color: var(--ink-muted)">{e(a["lead"])}</p>
    <img src="/og/aktualnosci/{a["slug"]}.jpg" alt="" width="1200" height="630" style="width: 100%; height: auto; border-radius: 20px; border: 1px solid var(--line)">
    {share(url)}
    {body}
    <div style="padding-top: 16px; border-top: 1px solid var(--line)"><span style="{MONO}; color: var(--ink-muted)">źródła</span><ul style="margin: 8px 0 0; padding-left: 20px; color: var(--ink-muted); font-size: 15px; line-height: 1.7">{src}</ul></div>
    {share(url)}
  </section>''')

cards = ''.join(f'''
    <a href="/aktualnosci/{a["slug"]}/" class="card kp-card" style="border: 1px solid var(--line); border-radius: 24px; background: var(--surface); display: flex; flex-direction: column; overflow: hidden; text-decoration: none">
      <img src="/og/aktualnosci/{a["slug"]}.jpg" alt="" width="1200" height="630" loading="lazy" style="width: 100%; height: auto; display: block; border-bottom: 1px solid var(--line)">
      <div style="padding: 24px 28px 28px; display: flex; flex-direction: column; gap: 10px; flex: 1">
        <span style="{MONO}; color: var(--ink-muted)"><time datetime="{a["date"]}">{pl(a["date"])}</time> · {e(a["tag"])}</span>
        <h2 style="margin: 0; font-size: 26px; font-weight: 600; letter-spacing: -0.02em; line-height: 1.15">{e(a["title"])}</h2>
        <p style="margin: 0; color: var(--ink-muted); font-size: 16px; line-height: 1.6">{e(a["lead"])}</p>
        <span class="go" style="color: var(--accent); margin-top: auto">Czytaj całość →</span>
      </div>
    </a>''' for a in sorted(ART, key=lambda x: x['date'], reverse=True))
open(os.path.join(ROOT, 'src/sections/strony/aktualnosci.html'), 'w').write(f'''<section id="aktualnosci" style="padding: 40px 64px 96px; display: flex; flex-direction: column; gap: 28px">
  <p style="margin: 0; {MONO}; color: var(--accent)">~/aktualnosci</p>
  <h1 style="margin: 0; font-weight: 600; font-size: 88px; line-height: 0.95; letter-spacing: -0.045em">Aktualności</h1>
  <p style="margin: 0; max-width: 680px; font-size: 18px; line-height: 1.55; color: var(--ink-muted)">Pełne wersje tego, co wrzucam na Facebooka i Instagrama, ze źródłami. W socialach jest skrót, tu możesz sprawdzić każdy fakt.</p>
  <div class="kp-stag" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 16px">{cards}
  </div>
</section>''')
og('index', '~/aktualnosci', 'Aktualności', 'Pełne wersje wpisów z Facebooka i Instagrama, ze źródłami.')
json.dump([{k: a[k] for k in ('slug', 'date', 'title', 'lead')} for a in ART], open(os.path.join(ROOT, 'src/lib/aktualnosci.json'), 'w'), ensure_ascii=False, indent=1)
print('ok', [a['slug'] for a in ART])
