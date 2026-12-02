import random
import streamlit as st

st.set_page_config(page_title="Quiz - Chirurgia", page_icon="🩺", layout="centered")

TESTS = {
    "Test 2025 Sławek": [
        # P_W01
        {
            "module": "P_W01",
            "q": "Kiedy cewnikowanie pacjenta jest błędem w sztuce:",
            "options": [
                "a. przy zwężeniu cewki moczowej",
                "b. przy urazach rdzenia kręgowego",
                "c. w obecności zakażenia cewki",
                "d. przy urazach cewki tylnej",
            ],
            "answer": 3,
            "explanation": "Przy podejrzeniu urazu (zerwania) cewki moczowej tylnej próba założenia cewnika przezcewkowego może zamienić częściowe przerwanie w całkowite i wprowadzić zakażenie do krwiaka. Postępowaniem z wyboru jest cystostomia nadłonowa.",
        },
        {
            "module": "P_W01",
            "q": "Bezbolesny krwiomocz najczęściej bywa objawem:",
            "options": [
                "a. kamicy dróg moczowych",
                "b. nowotworu dróg moczowych",
                "c. odmiedniczkowego zapalenia nerek",
                "d. gruźlicy",
            ],
            "answer": 1,
            "explanation": "Bezbolesny krwiomocz (szczególnie makroskopowy) to klasyczny objaw alarmowy nowotworów układu moczowego, zwłaszcza raka pęcherza moczowego i nerki. Kamicy i zakażeniom towarzyszą zwykle silny ból lub objawy dyzuryczne.",
        },
        {
            "module": "P_W01",
            "q": "Rak płuca najczęściej daje przerzuty do:",
            "options": [
                "a. Wątroba, kości, ośrodkowy układ nerwowy",
                "b. Nerki, nadnercza, płuca",
                "c. Jelito cienkie, jelito grube, pęcherz moczowy",
                "d. Trzustka, śledziona, gruczoł krokowy",
            ],
            "answer": 0,
            "explanation": "Rak płuca szerzy się drogą krwionośną najczęściej do wątroby, kości, ośrodkowego układu nerwowego (mózgu) oraz nadnerczy.",
        },
        {
            "module": "P_W01",
            "q": "Heparyny drobnocząsteczkowe podajemy w okresie okołooperacyjnym w celu:",
            "options": [
                "a. Przywrócenia prawidłowego ukrwienia kończyn",
                "b. Zapobiegania powikłaniom zakrzepowo-zatorowym",
                "c. Ułatwienia penetracji tkankowej antybiotyku",
                "d. Żadne z powyższych",
            ],
            "answer": 1,
            "explanation": "Zabieg operacyjny, uraz tkanek i unieruchomienie silnie zwiększają ryzyko zakrzepicy żył głębokich (ZŻG) oraz zatorowości płucnej (ZP). Heparyny drobnocząsteczkowe stanowią podstawę profilaktyki przeciwzakrzepowej.",
        },
        {
            "module": "P_W01",
            "q": "Appendectomia oznacza:",
            "options": [
                "a. Zapalenie wyrostka robaczkowego",
                "b. Badanie radiologiczne wyrostka robaczkowego",
                "c. Usunięcie wyrostka robaczkowego",
                "d. Nacięcie wyrostka robaczkowego",
            ],
            "answer": 2,
            "explanation": "Przyrostek '-ectomia' oznacza chirurgiczne wycięcie narządu (appendix = wyrostek robaczkowy). Zapalenie to appendicitis, a nacięcie określa przyrostek '-tomia'.",
        },
        # P_W03
        {
            "module": "P_W03",
            "q": "Przeciwwskazaniem do wykonania badania rezonansu magnetycznego (MR) NIE jest:",
            "options": [
                "a. choroba demielinizacyjna",
                "b. klaustrofobia",
                "c. proteza oczna, ciała obce w gałce ocznej",
                "d. obecność klipsów naczyniowych lub innych elementów pooperacyjnych",
            ],
            "answer": 0,
            "explanation": "Choroby demielinizacyjne (np. stwardnienie rozsiane) są głównym wskazaniem, a nie przeciwwskazaniem do wykonania MR. Przeciwwskazaniem są metaliczne/ferromagnetyczne ciała obce i implanty oraz względnie klaustrofobia.",
        },
        {
            "module": "P_W03",
            "q": "Pacjent przed wykonaniem cholangiopankreatografii wstecznej powinien zostać na czczo, co najmniej:",
            "options": [
                "a. 6 godzin",
                "b. 12 godzin",
                "c. 18 godzin",
                "d. 24 godziny",
            ],
            "answer": 0,
            "explanation": "Przed ECPW (ERCP) wymagane jest pozostawanie na czczo przez co najmniej 6 godzin, aby żołądek i dwunastnica były puste – zmniejsza to ryzyko zachłyśnięcia podczas sedacji i zapewnia dobrą widoczność endoskopową.",
        },
        {
            "module": "P_W03",
            "q": "Zgłaszanie przez chorego okresowej dysfagii jest wskazaniem do wykonania:",
            "options": [
                "a. bronchoskopii",
                "b. radiogramu klatki piersiowej",
                "c. pH-metrii przełyku",
                "d. endoskopii górnego odcinka przewodu pokarmowego",
            ],
            "answer": 3,
            "explanation": "Dysfagia (zaburzenia połykania) jest objawem alarmowym wymagającym pilnej gastroskopii w celu wykluczenia przeszkody mechanicznej, w szczególności nowotworu przełyku lub zwężenia.",
        },
        {
            "module": "P_W03",
            "q": "Na izbę przyjęć trafił pacjent z objawami silnego, tępego bólu w okolicy lędźwiowej, promieniującego do podbrzusza i wewnętrznej strony uda. Chory był niespokojny, zwymiotował i uskarżał się na wcześniejsze problemy z oddawaniem moczu. Objawy takie mogą wskazywać na:",
            "options": [
                "a. posocznicę moczową",
                "b. ostre odmiedniczkowe zapalenia nerek",
                "c. ostre zapalenie pęcherza moczowego",
                "d. atak kolki nerkowej",
            ],
            "answer": 3,
            "explanation": "To podręcznikowy obraz kolki nerkowej: silny ból w okolicy lędźwiowej promieniujący wzdłuż moczowodu do pachwiny i uda, niepokój ruchowy (pacjent nie potrafi znaleźć wygodnej pozycji), wymioty oraz objawy dyzuryczne.",
        },
        {
            "module": "P_W03",
            "q": "16-letnia dziewczyna została przyjęta na oddział z powodu połknięcia ciała obcego – igły. Badanie radiologiczne potwierdziło, że przedmiot znajduje się w jelicie. Pielęgniarka opiekująca się pacjentką może:",
            "options": [
                "a. podać środki przeczyszczające",
                "b. wykonać enemę",
                "c. obserwować czy nie występują objawy kliniczne świadczące o niedrożności lub przebiciu ściany przewodu pokarmowego",
                "d. poprosić, aby pacjentka codziennie zgłaszała się na badanie kontrolne do szpitala",
            ],
            "answer": 2,
            "explanation": "Przy ostrym ciele obcym w jelicie podanie środków przeczyszczających lub wykonanie lewatywy jest przeciwwskazane, bo nasilenie perystaltyki grozi perforacją ściany jelita. Konieczna jest ścisła obserwacja szpitalna pod kątem objawów otrzewnowych i niedrożności.",
        },
        # P_W05
        {
            "module": "P_W05",
            "q": "Hipokaliemia oznacza:",
            "options": [
                "a. Oznacza stężenie wapnia w surowicy krwi mniejsze niż 2,25 mmol/l",
                "b. Oznacza stężenie potasu w surowicy krwi mniejsze niż 3,6 mmol/l",
                "c. Oznacza stężenie potasu w surowicy krwi mniejsze niż 4,5 mmol/l",
                "d. Oznacza stężenie sodu w surowicy krwi mniejsze niż 135 mmol/l",
            ],
            "answer": 1,
            "explanation": "Hipokaliemia to obniżone stężenie potasu (kalium) w surowicy poniżej dolnej granicy normy (3,5–3,6 mmol/l). Odpowiedź A opisuje hipokalcemię, a D – hiponatremię.",
        },
        {
            "module": "P_W05",
            "q": "U kobiety lat 60 przebywającej w oddziale przy niestabilnej dławicy piersiowej i z utrwalonym migotaniem przedsionków nagle wystąpiły objawy: zblednięcie i ochłodzenie prawej kończyny górnej, osłabienie czucia i ruchomości w obrębie dłoni prawej, brak tętna nad tętnicą ramienną w dole łokciowym i poniżej, bez nasilonych dolegliwości bólowych. U chorej należy rozważyć następujące postępowanie terapeutyczne:",
            "options": [
                "a. leczenie trombolityczne",
                "b. podanie leków naczyniorozszerzających",
                "c. podanie leków naczyniorozszerzających i heparyny a w przypadku braku poprawy w ciągu 24 h, rozważyć leczenie operacyjne",
                "d. podanie heparyny i leczenie operacyjne",
            ],
            "answer": 3,
            "explanation": "Nagłe objawy ostrego niedokrwienia kończyny (bladość, ochłodzenie, brak tętna, deficyt czuciowo-ruchowy) u chorej z migotaniem przedsionków wskazują na zator tętniczy. Wymaga to natychmiastowego podania heparyny (ograniczenie narastania zakrzepu) i pilnego leczenia operacyjnego (embolektomii).",
        },
        {
            "module": "P_W05",
            "q": "Po stwierdzeniu ostrego niedokrwienia kończyny należy choremu podać heparynę i skierować do ośrodka specjalistycznego celem leczenia operacyjnego. Kiedy heparyny nie wolno podawać:",
            "options": [
                "a. w przypadku świeżego udaru mózgu",
                "b. gdy chory otrzymuje doustne antykoagulanty",
                "c. gdy podejrzewamy świeżą zmianę ogniskową w sercu",
                "d. we wszystkich powyższych sytuacjach",
            ],
            "answer": 0,
            "explanation": "Świeży udar mózgu stanowi przeciwwskazanie do podania heparyny ze względu na bardzo wysokie ryzyko krwawienia śródczaszkowego lub wtórnego ukrwotocznienia ogniska niedokrwiennego.",
        },
        {
            "module": "P_W05",
            "q": "W leczeniu wrzodu dwunastnicy ze współistniejącą infekcją Helicobacter pylori stosuje się:",
            "options": [
                "a. koloidalny cytrynian bizmutu, metronidazol i amoksycylinę",
                "b. omeprazol",
                "c. metronidazol",
                "d. IPP, amoksycylinę i klarytromycynę",
            ],
            "answer": 3,
            "explanation": "Klasyczny schemat eradykacji Helicobacter pylori (terapia potrójna) łączy inhibitor pompy protonowej (IPP) z dwoma antybiotykami – standardowo amoksycyliną i klarytromycyną.",
        },
        {
            "module": "P_W05",
            "q": "Zapobiegając zakażeniom okołooperacyjnym pierwszą dawkę antybiotyku należy podać:",
            "options": [
                "a. na noc przed planowanym zabiegiem",
                "b. 30 minut przed nacięciem skóry",
                "c. po wybudzeniu chorego po zabiegu",
                "d. wszystkie odpowiedzi są prawidłowe",
            ],
            "answer": 1,
            "explanation": "Okołooperacyjną profilaktykę antybiotykową podaje się dożylnie ok. 30–60 minut przed nacięciem skóry (zwykle podczas indukcji znieczulenia), aby w chwili otwarcia tkanek lek osiągnął optymalne stężenie bakteriobójcze.",
        },
        # P_W09
        {
            "module": "P_W09",
            "q": "Protokół ERAS to:",
            "options": [
                "a. współczesna kompleksowa formuła opieki pielęgniarskiej dla poprawy wyników leczenia",
                "b. współczesna kompleksowa formuła opieki okołooperacyjnej dla poprawy wyników leczenia",
                "c. współczesna kompleksowa formuła opieki pielęgniarskiej dla poprawy wyników pielęgnowania",
                "d. współczesna kompleksowa formuła opieki pooperacyjnej dla poprawy wyników rekonwalescencji",
            ],
            "answer": 1,
            "explanation": "ERAS (Enhanced Recovery After Surgery) to wielodyscyplinarny, oparty na dowodach protokół kompleksowej opieki okołooperacyjnej (obejmujący okres przed-, śród- i pooperacyjny), który redukuje stres operacyjny i liczbę powikłań.",
        },
        {
            "module": "P_W09",
            "q": "Uwzględniając zalecenia protokołu ERAS cewnik do pęcherza moczowego wprowadza się jedynie przed większymi zabiegami chirurgicznymi i zaleca się jak najszybsze usunięcie w okresie pooperacyjnym optymalnie w ciągu:",
            "options": [
                "a. 8 godzin od zabiegu",
                "b. 12 godzin od zabiegu",
                "c. 24 godzin od zabiegu",
                "d. 48 godzin od zabiegu",
            ],
            "answer": 2,
            "explanation": "Zgodnie z ERAS cewnik Foleya należy usunąć jak najwcześniej, optymalnie w ciągu 24 godzin od zabiegu. Zmniejsza to ryzyko zakażenia dróg moczowych (ZUM) i ułatwia wczesną mobilizację pacjenta.",
        },
        {
            "module": "P_W09",
            "q": "Uwzględniając protokół ERAS najważniejsze elementy przedoperacyjnego przygotowania pacjenta to:",
            "options": [
                "a. rezygnacja z palenia tytoniu i nadużywania alkoholu",
                "b. wykonać wszystkie możliwe konsultacje specjalistyczne (także opieki psychiatrycznej)",
                "c. rezygnacja z regularnego wysiłku fizycznego, ponieważ po zabiegu trzeba z niego zrezygnować",
                "d. dostarczenie ogólnych informacji dla wiedzy pacjenta o planie leczenia, planowanym zabiegu i opiece pooperacyjnej",
            ],
            "answer": 0,
            "explanation": "Kluczowym elementem prehabilitacji w ERAS jest zaprzestanie palenia tytoniu i ograniczenie/odstawienie alkoholu (optymalnie na min. 4 tygodnie przed zabiegiem), co istotnie zmniejsza ryzyko powikłań płucnych, krążeniowych i zaburzeń gojenia rany.",
        },
        {
            "module": "P_W09",
            "q": "Jednym z elementów protokołu opartego na zasadach ERAS dotyczącego maksymalnego skrócenia czasu głodzenia jest:",
            "options": [
                "a. Podanie doustne wysokowęglowodanowego napoju na 2-3 h przed operacją",
                "b. Podanie dożylne wysokowęglowodanowego roztworu na 2-3 h przed operacją",
                "c. Podanie doustne wysokowęglowodanowego napoju na 6-10 h przed operacją",
                "d. Podanie dożylne wysokowęglowodanowego roztworu na 6-10 h przed operacją",
            ],
            "answer": 0,
            "explanation": "Doustne podanie klarownego napoju bogatowęglowodanowego na 2–3 godziny przed operacją jest bezpieczne (nie zwiększa ryzyka zachłyśnięcia), zmniejsza dyskomfort pacjenta i ogranicza pooperacyjną insulinooporność.",
        },
        {
            "module": "P_W09",
            "q": "Według ERAS zgłębniki nosowo-żołądkowe stosuje się jedynie u pacjentów:",
            "options": [
                "a. Z pooperacyjnymi wymiotami, aby odbarczyć żołądek, co pomaga w ustąpieniu objawów",
                "b. Z pooperacyjnymi nudnościami, aby odbarczyć żołądek, co pomaga w ustąpieniu objawów",
                "c. Z pooperacyjnymi nudnościami i wymiotami, aby odbarczyć żołądek aż do ustąpienia objawów",
                "d. Z pooperacyjnymi nudnościami i wymiotami krótkotrwale, aby odbarczyć żołądek, co pomaga w ustąpieniu objawów",
            ],
            "answer": 3,
            "explanation": "Protokół ERAS odradza rutynowe pozostawianie zgłębnika nosowo-żołądkowego po operacji, gdyż zwiększa to ryzyko powikłań płucnych i opóźnia powrót perystaltyki. Stosuje się go wyłącznie krótkotrwale u chorych z pooperacyjnymi nudnościami i wymiotami.",
        },
        # P_W10
        {
            "module": "P_W10",
            "q": "Objawy krwawienia z górnego odcinka przewodu pokarmowego to:",
            "options": [
                "a. smoliste stolce",
                "b. krwawy stolec",
                "c. fusowate wymioty",
                "d. prawidłowe A i C",
            ],
            "answer": 3,
            "explanation": "Krew pochodząca z górnego odcinka przewodu pokarmowego reaguje z kwasem solnym w żołądku (powstaje hematyna), co objawia się fusowatymi wymiotami oraz czarnymi, smolistymi stolcami. Świeża krew w stolcu częściej wskazuje na dolny odcinek PP.",
        },
        {
            "module": "P_W10",
            "q": "Zgłębnik przełykowo-żołądkowy z balonami (Sengstakena-Blakemora) jest stosowany w celu:",
            "options": [
                "a. Pobierania treści dwunastniczej do badań diagnostycznych",
                "b. Przedłużonego odbarczania żołądka",
                "c. Tamowania krwawienia z żylaków przełyku",
                "d. Podawania żywienia dojelitowego",
            ],
            "answer": 2,
            "explanation": "Zgłębnik Sengstakena-Blakemora ma balon żołądkowy i przełykowy, które po napompowaniu mechanicznie uciskają krwawiące żylaki przełyku lub dna żołądka (stosowany doraźnie w masywnych krwotokach, gdy endoskopia jest nieskuteczna lub niedostępna).",
        },
        {
            "module": "P_W10",
            "q": "Triada Charcota występuje:",
            "options": [
                "a. W przewlekłym zapaleniu pęcherzyka żółciowego",
                "b. W perforacji przewodu pokarmowego",
                "c. W zakażeniu dróg żółciowych",
                "d. Marskości wątroby",
            ],
            "answer": 2,
            "explanation": "Triada Charcota to ból w prawym podżebrzu, gorączka z dreszczami oraz żółtaczka – klasyczny zespół objawów ostrego zapalenia (zakażenia) dróg żółciowych.",
        },
        {
            "module": "P_W10",
            "q": "Uchyłek Meckela może być źródłem krwawienia z przewodu pokarmowego ze względu na:",
            "options": [
                "a. Towarzyszące anomalie naczyniowe przewodu żółtkowo-jelitowego",
                "b. Brak tkanki mięśniowej w obrębie uchyłka",
                "c. Obecność ektopicznej błony śluzowej",
                "d. Towarzyszące zespoły zaburzeń krzepnięcia",
            ],
            "answer": 2,
            "explanation": "W uchyłku Meckela często znajduje się ektopiczna błona śluzowa żołądka wydzielająca kwas solny. Powoduje to trawienie i owrzodzenie sąsiadującej błony śluzowej jelita krętego, prowadząc do krwawień.",
        },
        {
            "module": "P_W10",
            "q": "Wstrząs septyczny charakteryzuje się:",
            "options": [
                "a. ciśnieniem tętniczym krwi poniżej 90 mmHg",
                "b. temperaturą powyżej 39°C lub poniżej 36.6°C",
                "c. zaburzeniami oddychania (tachypnoe) lub/i zaburzeniami krążenia (tachykardia)",
                "d. wszystkimi powyższymi",
            ],
            "answer": 3,
            "explanation": "Wstrząs septyczny łączy objawy uogólnionej reakcji zapalnej (wysoka gorączka lub hipotermia, tachykardia, tachypnoe) z ciężką hipotonią (ciśnienie skurczowe poniżej 90 mmHg) prowadzącą do hipoperfuzji narządów.",
        },
        # P_W11
        {
            "module": "P_W11",
            "q": "Pacjenci w starszym wieku w większym stopniu są narażeni na wystąpienie pozabiegowych powikłań:",
            "options": [
                "a. krążeniowych",
                "b. płucnych",
                "c. neurologicznych",
                "d. ze strony rany pooperacyjnej",
            ],
            "answer": 1,
            "explanation": "Wraz z wiekiem maleje rezerwa oddechowa, elastyczność tkanki płucnej, siła mięśni oddechowych i efektywność odruchu kaszlowego. W połączeniu z bólem i unieruchomieniem po operacji sprawia to, że powikłania płucne (niedodma, zapalenie płuc) występują szczególnie często.",
        },
        {
            "module": "P_W11",
            "q": "Która z wartości indeksu masy ciała (BMI) wskazuje w ocenie stanu odżywienia chorego na ryzyko niedożywienia?",
            "options": [
                "a. 25 – 29,9",
                "b. 20 – 24,9",
                "c. 18 – 19,9",
                "d. 17 – 17,9",
            ],
            "answer": 2,
            "explanation": "W klinicznej ocenie stanu odżywienia przedział BMI 18–19,9 kg/m² sygnalizuje ryzyko niedożywienia (wartości 17–17,9 wskazują już na rozwinięte niedożywienie, a 20–24,9 to norma).",
        },
        {
            "module": "P_W11",
            "q": "W procesie gojenia się rany rychłozrost występuje w ranie:",
            "options": [
                "a. oparzeniowej",
                "b. powstałej wskutek złamania otwartego",
                "c. czystej, bez zakażenia",
                "d. z rozległym zniszczeniem i ubytkiem tkanek",
            ],
            "answer": 2,
            "explanation": "Gojenie przez rychłozrost (per primam intentionem) dotyczy ran czystych, bez zakażenia i ubytku tkanek, których gładkie brzegi zostały zbliżone (np. rana pooperacyjna). Rany zakażone, oparzeniowe i z ubytkiem goją się przez ziarninowanie.",
        },
        {
            "module": "P_W11",
            "q": "Aby zminimalizować ryzyko zakażenia, przedoperacyjne strzyżenie skóry najkorzystniej jest wykonać:",
            "options": [
                "a. w dniu operacji",
                "b. 12 h przed zabiegiem",
                "c. bezpośrednio przed zabiegiem",
                "d. w przeddzień operacji",
            ],
            "answer": 2,
            "explanation": "Strzyżenie (zamiast golenia żyletką) wykonuje się bezpośrednio przed zabiegiem. Wcześniejsze usuwanie owłosienia powoduje mikrourazy naskórka, które zdążą ulec kolonizacji bakteryjnej przed nacięciem skóry, zwiększając ryzyko ZMO.",
        },
        {
            "module": "P_W11",
            "q": "Wskazaniami do żywienia dożylnego w chirurgii są:",
            "options": [
                "a. długotrwała utrata przytomności, rozległe oparzenia przełyku, zespół złego wchłaniania",
                "b. niedożywienie chorego przygotowywanego do zabiegu operacyjnego, odma wentylowa, illeostomia",
                "c. konieczność żywienia wyłącznie dożylnego w okresie pooperacyjnym, gastrektomia, niskie wartości białka całkowitego",
                "d. niewydolność wątroby i nerek, gastrostomia, żylaki przełyku",
            ],
            "answer": 0,
            "explanation": "Żywienie pozajelitowe (dożylne) wdraża się, gdy nie można bezpiecznie lub skutecznie wykorzystać przewodu pokarmowego (np. rozległe oparzenia przełyku, ciężki zespół złego wchłaniania). Pozostałe zestawy zawierają stany niebędące wskazaniami, jak odma wentylowa czy gastrostomia.",
        },
        # P_W14
        {
            "module": "P_W14",
            "q": "Znieczulenie regionalne podpajęczynówkowe uzyskuje się przez podanie środka miejscowo znieczulającego, najczęściej w:",
            "options": [
                "a. odcinek lędźwiowy kręgosłupa między drugim i trzecim kręgiem lędźwiowym",
                "b. przestrzeń lędźwiową, najczęściej na wysokości L3 – L4",
                "c. przestrzeń zewnątrzoponową",
                "d. okolice pni nerwowych, w której będzie wykonywany zabieg operacyjny",
            ],
            "answer": 1,
            "explanation": "Rdzeń kręgowy u dorosłych kończy się zazwyczaj na wysokości L1–L2, dlatego nakłucie przestrzeni podpajęczynówkowej wykonuje się niżej – najczęściej w przestrzeni L3–L4 (lub L4–L5), co chroni rdzeń przed uszkodzeniem.",
        },
        {
            "module": "P_W14",
            "q": "Oceniając wg skali Glasgow głębokość śpiączki należy obserwować:",
            "options": [
                "a. otwieranie oczu, mowę, orientację w czasie",
                "b. orientację w czasie i miejscu, rozpoznawanie osób",
                "c. otwieranie oczu, najlepszą reakcję ruchową, najlepszą reakcję słowną na zadawane pytania",
                "d. reakcję na ból, otwieranie oczu, orientację w czasie",
            ],
            "answer": 2,
            "explanation": "Skala Glasgow (GCS) ocenia poziom przytomności w trzech kategoriach: otwieranie oczu (1–4 pkt), najlepsza reakcja słowna (1–5 pkt) i najlepsza reakcja ruchowa (1–6 pkt), łącznie od 3 do 15 punktów.",
        },
        {
            "module": "P_W14",
            "q": "Podczas znieczulenia podpajęczynówkowego wśród pacjentów obserwuje się niekiedy:",
            "options": [
                "a. Spadek ciśnienia tętniczego krwi, nudności, wymioty, bóle głowy",
                "b. Wzrost ciśnienia tętniczego krwi, nudności, wymioty, tachykardię",
                "c. Bóle głowy, zaburzenia oddychania, wzrost diurezy godzinowej",
                "d. Zaburzenia mowy, obrzęki na kończynach dolnych, nudności",
            ],
            "answer": 0,
            "explanation": "Blokada włókien współczulnych w znieczuleniu podpajęczynówkowym rozszerza naczynia i obniża ciśnienie tętnicze, co wtórnie wywołuje nudności i wymioty. Ponadto wyciek płynu mózgowo-rdzeniowego może powodować popunkcyjne bóle głowy.",
        },
        {
            "module": "P_W14",
            "q": "Pacjent po zabiegu operacyjnym w znieczuleniu zewnątrzoponowym lub podpajęczynówkowym przyjmuje pozycję:",
            "options": [
                "a. płaską na grzbiecie lub boku z głową uniesioną pod kątem 30°",
                "b. na plecach półwysoką",
                "c. na brzuchu z głową na boku",
                "d. na plecach z głową uniesioną pod kątem 60°",
            ],
            "answer": 0,
            "explanation": "Pozycja płaska na grzbiecie lub na boku z lekkim uniesieniem głowy (30°) stabilizuje ciśnienie tętnicze, zmniejsza ryzyko popunkcyjnych bólów głowy i chroni drogi oddechowe w razie nudności.",
        },
        {
            "module": "P_W14",
            "q": "W czasie znieczulenia ogólnego są zniesione:",
            "options": [
                "a. tylko świadomość",
                "b. świadomość, ból, odruchy i napięcie mięśniowe",
                "c. świadomość, napięcie mięśniowe i ból",
                "d. świadomość i ból",
            ],
            "answer": 1,
            "explanation": "Pełne znieczulenie ogólne zapewnia cztery elementy: zniesienie świadomości (sen), zniesienie bólu (analgezja), zniesienie niepożądanych odruchów oraz zniesienie napięcia mięśniowego (zwiotczenie).",
        },
    ],
    # Tutaj możesz w przyszłości dopisywać kolejne testy, np.:
    # "Test 2026 – Inny zestaw": [ ... ],
}


def start_quiz(test_name, selected_modules, shuffle):
    pool = [q for q in TESTS[test_name] if q["module"] in selected_modules]
    if shuffle:
        random.shuffle(pool)
    st.session_state.current_test = test_name
    st.session_state.quiz_questions = pool
    st.session_state.current_idx = 0
    st.session_state.score = 0
    st.session_state.answered = False
    st.session_state.wrong_answers = []
    st.session_state.run_id = st.session_state.get("run_id", 0) + 1


with st.sidebar:
    st.header("Wybór testu")
    selected_test = st.radio(
        "Dostępne testy:",
        options=list(TESTS.keys()),
    )

    st.divider()
    st.header("Ustawienia")
    test_modules = sorted(list({q["module"] for q in TESTS[selected_test]}))
    selected_modules = st.multiselect(
        "Wybierz moduły:",
        options=test_modules,
        default=test_modules,
        key=f"modules_{selected_test}",
    )
    shuffle = st.checkbox("Losuj kolejność pytań", value=True)

    if st.button("Rozpocznij / Resetuj test", use_container_width=True):
        if selected_modules:
            start_quiz(selected_test, selected_modules, shuffle)
            st.rerun()
        else:
            st.warning("Wybierz przynajmniej jeden moduł.")

# Automatyczne uruchomienie lub przełączenie testu
if st.session_state.get("current_test") != selected_test:
    start_quiz(selected_test, test_modules, shuffle)

st.title(f"🩺 {selected_test}")

questions = st.session_state.quiz_questions
idx = st.session_state.current_idx

if idx < len(questions):
    q = questions[idx]
    st.progress(idx / len(questions))
    st.caption(
        f"Moduł: **{q['module']}** | Pytanie **{idx + 1}** z **{len(questions)}** | Wynik: **{st.session_state.score}**"
    )
    st.subheader(q["q"])

    choice = st.radio(
        "Wybierz odpowiedź:",
        options=range(len(q["options"])),
        format_func=lambda i: q["options"][i],
        key=f"radio_{st.session_state.run_id}_{idx}",
        disabled=st.session_state.answered,
    )

    col1, col2 = st.columns(2)
    if not st.session_state.answered:
        if col1.button("Sprawdź", type="primary", use_container_width=True):
            st.session_state.answered = True
            if choice == q["answer"]:
                st.session_state.score += 1
            else:
                st.session_state.wrong_answers.append((q, choice))
            st.rerun()
    else:
        if choice == q["answer"]:
            st.success("Dobrze!")
        else:
            st.error(f"Błąd. Poprawna odpowiedź: **{q['options'][q['answer']]}**")

        st.info(f"**Wyjaśnienie:** {q['explanation']}")

        if col2.button("Następne pytanie ➡️", type="primary", use_container_width=True):
            st.session_state.current_idx += 1
            st.session_state.answered = False
            st.rerun()
else:
    st.progress(1.0)
    total = len(questions)
    score = st.session_state.score
    pct = round((score / total) * 100, 1) if total else 0
    st.success(f"Koniec testu ({selected_test})! Wynik: **{score} / {total}** ({pct}%)")

    if st.session_state.wrong_answers:
        st.subheader("Pytania do powtórki:")
        for q, user_choice in st.session_state.wrong_answers:
            with st.expander(f"[{q['module']}] {q['q']}"):
                st.write(f"❌ Twoja odpowiedź: {q['options'][user_choice]}")
                st.write(f"✅ Poprawna odpowiedź: **{q['options'][q['answer']]}**")
                st.info(f"**Wyjaśnienie:** {q['explanation']}")

    if st.button(
        "Powtórz tylko błędne pytania", disabled=not st.session_state.wrong_answers
    ):
        st.session_state.quiz_questions = [
            item[0] for item in st.session_state.wrong_answers
        ]
        st.session_state.current_idx = 0
        st.session_state.score = 0
        st.session_state.answered = False
        st.session_state.wrong_answers = []
        st.session_state.run_id += 1
        st.rerun()
