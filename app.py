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
"Pytania dodatkowe z wykładów": [
        # P_W01 (10 pytań)
        {
            "module": "P_W01",
            "q": "Co oznacza pojęcie cholecystectomia?",
            "options": [
                "a. Nacięcie pęcherzyka żółciowego",
                "b. Chirurgiczne usunięcie pęcherzyka żółciowego",
                "c. Zespolenie pęcherzyka żółciowego z dwunastnicą",
                "d. Drenaż zewnętrzny dróg żółciowych",
            ],
            "answer": 1,
            "explanation": "Przyrostek '-ectomia' oznacza wycięcie narządu, a 'cholecystis' to pęcherzyk żółciowy. Nacięcie określa przyrostek '-tomia', a zespolenie '-stomia'.",
        },
        {
            "module": "P_W01",
            "q": "Który objaw jest charakterystyczny dla uszkodzenia nerwu krtaniowego wstecznego po operacji tarczycy (tyreoidektomii)?",
            "options": [
                "a. Tężyczka i dodatni objaw Chvostka",
                "b. Znaczny spadek temperatury ciała",
                "c. Chrypka, bezgłos lub duszność krtaniowa",
                "d. Nadciśnienie tętnicze i bradykardia",
            ],
            "answer": 2,
            "explanation": "Nerw krtaniowy wsteczny unerwia mięśnie krtani (fałdy głosowe). Jednostronne uszkodzenie daje chrypkę, a obustronne może prowadzić do ostrej duszności i niewydolności oddechowej.",
        },
        {
            "module": "P_W01",
            "q": "Najczęstszym powikłaniem metabolicznym po całkowitej resekcji tarczycy wynikającym z uszkodzenia lub usunięcia przytarczyc jest:",
            "options": [
                "a. Hipokalcemia (tężyczka pooperacyjna)",
                "b. Hiperkalcemia",
                "c. Hiperkaliemia",
                "d. Hipoglikemia",
            ],
            "answer": 0,
            "explanation": "Niedobór parathormonu po uszkodzeniu przytarczyc powoduje spadek stężenia wapnia we krwi (hipokalcemię), co objawia się parestezjami wokół ust i palców oraz skurczami mięśniowymi (tężyczką).",
        },
        {
            "module": "P_W01",
            "q": "Przełom tarczycowy (tyreotoksyczny) to stan bezpośredniego zagrożenia życia objawiający się m.in.:",
            "options": [
                "a. Hipotermią, bradykardią i sennością",
                "b. Obrzękiem śluzowatym i hipowentylacją",
                "c. Bezmoczem i hiponatremią",
                "d. Wysoką gorączką, znaczną tachykardią oraz pobudzeniem lub zaburzeniami świadomości",
            ],
            "answer": 3,
            "explanation": "Przełom tarczycowy to gwałtowne załamanie homeostazy w ciężkiej nadczynności tarczycy (np. po operacji u nieprzygotowanego chorego), z hipertermią, tachykardią/migotaniem przedsionków i objawami ze strony OUN.",
        },
        {
            "module": "P_W01",
            "q": "Odma opłucnowa prężna (zastawkowa) wymaga natychmiastowego postępowania doraźnego, którym jest:",
            "options": [
                "a. Ułożenie pacjenta w pozycji Trendelenburga",
                "b. Odbarczenie jamy opłucnej (nakłucie igłą / drenaż opłucnowy)",
                "c. Podanie leków moczopędnych",
                "d. Założenie ciasnego opatrunku uciskowego na całą klatkę piersiową",
            ],
            "answer": 1,
            "explanation": "W odmie prężnej powietrze dostaje się do jamy opłucnej przy wdechu i nie może uciec, co przesuwa śródpiersie i uciska serce oraz duże naczynia. Ratunkiem jest natychmiastowe odbarczenie opłucnej.",
        },
        {
            "module": "P_W01",
            "q": "Który zestaw czynników tworzy triadę Virchowa sprzyjającą powstawaniu zakrzepicy żylnej?",
            "options": [
                "a. Nadkrzepliwość krwi, uszkodzenie śródbłonka naczyniowego, zwolnienie przepływu krwi",
                "b. Hipotonia, bradykardia, niedokrwistość",
                "c. Gorączka, żółtaczka, ból w prawym podżebrzu",
                "d. Poszerzenie źrenic, bezdech, sinica",
            ],
            "answer": 0,
            "explanation": "Triada Virchowa opisuje trzy główne mechanizmy patogenezy zakrzepicy: zastój (zwolnienie) krwi, uszkodzenie ściany naczynia oraz stan nadkrzepliwości – wszystkie trzy nasilają się w okresie okołooperacyjnym.",
        },
        {
            "module": "P_W01",
            "q": "Drenaż jamy opłucnej (układ zamknięty z zastawką wodną) ma za zadanie przede wszystkim:",
            "options": [
                "a. Podawanie antybiotyków bezpośrednio do drzewa oskrzelowego",
                "b. Prowadzenie wentylacji mechanicznej płuc",
                "c. Usunięcie powietrza lub płynu z jamy opłucnej i przywrócenie ujemnego ciśnienia śródopłucnowego",
                "d. Pomiar ciśnienia w tętnicy płucnej",
            ],
            "answer": 2,
            "explanation": "Zastawka wodna pozwala na ewakuację powietrza i płynu z jamy opłucnej na zewnątrz, jednocześnie uniemożliwiając ich cofanie się, dzięki czemu płuco może się ponownie rozprężyć.",
        },
        {
            "module": "P_W01",
            "q": "Główną zaletą chirurgii małoinwazyjnej (laparoskopowej) w porównaniu z klasyczną laparotomią jest:",
            "options": [
                "a. Brak konieczności stosowania znieczulenia ogólnego",
                "b. Całkowity brak ryzyka powikłań zakrzepowo-zatorowych",
                "c. Możliwość wykonania zabiegu bez zachowania zasad aseptyki",
                "d. Mniejszy uraz tkanek, mniejszy ból pooperacyjny i krótsza hospitalizacja",
            ],
            "answer": 3,
            "explanation": "Zabiegi laparoskopowe wiążą się z mniejszym urazem powłok brzusznych, mniejszą utratą krwi, słabszym bólem pooperacyjnym, mniejszym ryzykiem zakażenia rany oraz szybszą rekonwalescencją.",
        },
        {
            "module": "P_W01",
            "q": "W diagnostyce i monitorowaniu leczenia raka gruczołu krokowego podstawowym markerem biochemicznym jest:",
            "options": [
                "a. CA-125",
                "b. AFP",
                "c. PSA",
                "d. CEA",
            ],
            "answer": 2,
            "explanation": "PSA (swoisty antygen sterczowy) jest markerem swoistym dla tkanki gruczołu krokowego, szeroko stosowanym w diagnostyce i monitorowaniu raka prostaty.",
        },
        {
            "module": "P_W01",
            "q": "Pojęcie aseptyka w chirurgii oznacza postępowanie mające na celu:",
            "options": [
                "a. Niszczenie drobnoustrojów już obecnych w ranie za pomocą środków odkażających",
                "b. Niedopuszczenie do przedostania się drobnoustrojów do pola operacyjnego i rany (jałowość)",
                "c. Rutynowe podawanie antybiotyków wszystkim pacjentom na oddziale",
                "d. Wyłącznie mechaniczne oczyszczenie rany z tkanek martwiczych",
            ],
            "answer": 1,
            "explanation": "Aseptyka to utrzymanie środowiska wolnego od drobnoustrojów (sterylne narzędzia, rękawiczki, obłożenia), natomiast antyseptyka oznacza odkażanie żywych tkanek (skóry, błon śluzowych, ran).",
        },
        # P_W03 (10 pytań)
        {
            "module": "P_W03",
            "q": "Które badanie jest złotym standardem w szybkiej przyłóżkowej ocenie wolnego płynu w jamie otrzewnej i osierdziu u pacjenta po urazie wielonarządowym?",
            "options": [
                "a. Scyntygrafia wątroby",
                "b. Kolonoskopia",
                "c. Rezonans magnetyczny jamy brzusznej",
                "d. Badanie USG typu FAST (eFAST)",
            ],
            "answer": 3,
            "explanation": "Badanie FAST (Focused Assessment with Sonography for Trauma) pozwala w kilka minut przy łóżku chorego wykryć wolny płyn (krew) w jamie otrzewnej i worku osierdziowym, a w wersji eFAST także odmę i krwiak opłucnej.",
        },
        {
            "module": "P_W03",
            "q": "Obecność wolnego powietrza pod kopułami przepony na zdjęciu RTG jamy brzusznej wykonanym w pozycji stojącej świadczy o:",
            "options": [
                "a. Perforacji przewodu pokarmowego",
                "b. Niepowikłanej kamicy pęcherzyka żółciowego",
                "c. Ostrej kolce nerkowej",
                "d. Niepękniętym tętniaku aorty brzusznej",
            ],
            "answer": 0,
            "explanation": "Wolny gaz w jamie otrzewnej gromadzący się pod przeponą (objaw sierpa powietrza) to klasyczny radiologiczny objaw przedziurawienia (perforacji) przewodu pokarmowego, np. wrzodu żołądka lub dwunastnicy.",
        },
        {
            "module": "P_W03",
            "q": "Poziomy płynu w poszerzonych pętlach jelitowych na przeglądowym zdjęciu RTG jamy brzusznej są charakterystyczne dla:",
            "options": [
                "a. Ostrego zapalenia pęcherza moczowego",
                "b. Niedrożności przewodu pokarmowego",
                "c. Niepowikłanej choroby refluksowej",
                "d. Przewlekłego zapalenia żołądka",
            ],
            "answer": 1,
            "explanation": "W niedrożności jelit dochodzi do zalegania treści płynnej i gazów powyżej przeszkody, co na zdjęciu RTG w pozycji stojącej daje charakterystyczny obraz poziomów płynu.",
        },
        {
            "module": "P_W03",
            "q": "Przed podaniem jodowego środka kontrastowego do badania tomografii komputerowej (TK) kluczowa jest ocena:",
            "options": [
                "a. Stężenia bilirubiny i aktywności amylazy",
                "b. Wyłącznie liczby płytek krwi",
                "c. Wydolności nerek (kreatynina, eGFR) oraz wywiadu w kierunku alergii i chorób tarczycy",
                "d. Wyłącznie grupy krwi pacjenta",
            ],
            "answer": 2,
            "explanation": "Środki kontrastowe zawierające jod mogą powodować nefropatię pokontrastową, reakcje anafilaktyczne oraz nadczynność tarczycy, dlatego przed badaniem ocenia się funkcję nerek (kreatynina/eGFR), alergie oraz stan tarczycy (TSH).",
        },
        {
            "module": "P_W03",
            "q": "Prawidłowe przygotowanie pacjenta do planowej kolonoskopii obejmuje przede wszystkim:",
            "options": [
                "a. Pozostanie na czczo przez 4 godziny bez leków przeczyszczających",
                "b. Dietę ubogoresztkową/płynną i przyjęcie doustnego preparatu przeczyszczającego (np. makrogolu) w celu dokładnego oczyszczenia jelita",
                "c. Wykonanie wyłącznie jednej małej wlewki doodbytniczej tuż przed badaniem",
                "d. Całkowite odstawienie płynów na 24 godziny przed badaniem",
            ],
            "answer": 1,
            "explanation": "Dokładne oczyszczenie jelita grubego za pomocą preparatów przeczyszczających (najczęściej w dawce dzielonej) i odpowiedniego nawodnienia jest warunkiem wiarygodnej oceny błony śluzowej podczas kolonoskopii.",
        },
        {
            "module": "P_W03",
            "q": "Po gastroskopii wykonanej w znieczuleniu miejscowym gardła (lidokainą) pacjent nie powinien jeść ani pić przez ok. 1–2 godziny, ponieważ:",
            "options": [
                "a. Zniesiony odruch gardłowy zwiększa ryzyko zachłyśnięcia",
                "b. Może dojść do natychmiastowej perforacji żołądka",
                "c. Środek znieczulający unieczynnia enzymy trawienne",
                "d. Pokarm zaburza wynik pobranej biopsji",
            ],
            "answer": 0,
            "explanation": "Miejscowe znieczulenie gardła znosi odruchy obronne (gardłowy i kaszlowy). Spożywanie pokarmów lub płynów przed powrotem pełnego czucia grozi aspiracją treści do dróg oddechowych.",
        },
        {
            "module": "P_W03",
            "q": "Który objaw w badaniu przedmiotowym jamy brzusznej świadczy o podrażnieniu otrzewnej?",
            "options": [
                "a. Dodatni objaw Goldflama",
                "b. Dodatni objaw Babińskiego",
                "c. Dodatni objaw Homansa",
                "d. Dodatni objaw Blumberga (silniejszy ból przy gwałtownym oderwaniu ręki od powłok)",
            ],
            "answer": 3,
            "explanation": "Objaw Blumberga (objaw odbicia) jest klasycznym objawem otrzewnowym świadczącym o zapaleniu lub podrażnieniu otrzewnej ściennej (np. w perforacji lub zapaleniu wyrostka).",
        },
        {
            "module": "P_W03",
            "q": "W podejrzeniu zatorowości płucnej badaniem obrazowym z wyboru pozwalającym na potwierdzenie rozpoznania jest:",
            "options": [
                "a. USG jamy brzusznej",
                "b. Bronchoskopia",
                "c. Angiografia tomografii komputerowej (angio-TK) tętnic płucnych",
                "d. Przeglądowe RTG jamy brzusznej",
            ],
            "answer": 2,
            "explanation": "Angio-TK tętnic płucnych jest badaniem pierwszego wyboru w diagnostyce zatorowości płucnej – pozwala bezpośrednio uwidocznić skrzepliny w świetle naczyń płucnych.",
        },
        {
            "module": "P_W03",
            "q": "Wstępna ocena pacjenta po ciężkim urazie według schematu ABCDE zaczyna się zawsze od oceny i zabezpieczenia:",
            "options": [
                "a. Krążenia i tamowania krwotoków (C)",
                "b. Drożności dróg oddechowych z jednoczesną stabilizacją odcinka szyjnego kręgosłupa (A)",
                "c. Stanu neurologicznego w skali Glasgow (D)",
                "d. Rozebrania pacjenta i oceny urazów całego ciała (E)",
            ],
            "answer": 1,
            "explanation": "W protokole urazowym ABCDE (wyłączając masywny krwotok zewnętrzny wymagający natychmiastowego zatamowania w schemacie cABCDE) pierwszym krokiem jest A – Airway z ochroną kręgosłupa szyjnego.",
        },
        {
            "module": "P_W03",
            "q": "Dodatni objaw Goldflama (bolesność przy wstrząsaniu okolicy lędźwiowej) ma znaczenie diagnostyczne głównie w podejrzeniu:",
            "options": [
                "a. Ostrego odmiedniczkowego zapalenia nerek lub kamicy nerkowej",
                "b. Zapalenia wyrostka robaczkowego",
                "c. Pęknięcia śledziony",
                "d. Zapalenia pęcherzyka żółciowego",
            ],
            "answer": 0,
            "explanation": "Objaw Goldflama powstaje w wyniku rozciągnięcia torebki nerki (wskutek obrzęku zapalnego lub zastoju moczu) i jest typowy dla ostrego odmiedniczkowego zapalenia nerek oraz kolki nerkowej.",
        },
        # P_W05 (10 pytań)
        {
            "module": "P_W05",
            "q": "Klasycznym objawem przewlekłego niedokrwienia kończyn dolnych (miażdżycy zarostowej tętnic) jest:",
            "options": [
                "a. Ból ustępujący wyłącznie po wysokim uniesieniu kończyny",
                "b. Masywny, ciepły obrzęk obu kończyn bez zaburzeń tętna",
                "c. Chromanie przestankowe (ból mięśni łydek podczas marszu ustępujący w spoczynku)",
                "d. Sinica ograniczona wyłącznie do twarzy",
            ],
            "answer": 2,
            "explanation": "Chromanie przestankowe wynika ze zbyt małego dopływu utlenowanej krwi do pracujących mięśni kończyn dolnych przez zwężone miażdżycowo tętnice; po zatrzymaniu się ból ustępuje.",
        },
        {
            "module": "P_W05",
            "q": "Do klasycznych objawów ostrego niedokrwienia kończyny (reguła 6P Pratta) NIE należy:",
            "options": [
                "a. Ból (pain) i bladość (pallor)",
                "b. Brak tętna (pulselessness) i parestezje (paresthesia)",
                "c. Porażenie (paralysis) i ochłodzenie (poikilothermia)",
                "d. Nadmierne ocieplenie i zaczerwienienie skóry kończyny",
            ],
            "answer": 3,
            "explanation": "W ostrym niedokrwieniu kończyna jest blada i chłodna z powodu braku napływu krwi tętniczej. Zaczerwienienie i ocieplenie są typowe dla stanu zapalnego lub zakrzepicy żylnej.",
        },
        {
            "module": "P_W05",
            "q": "Pęknięcie tętniaka aorty brzusznej charakteryzuje się klasyczną triadą objawów:",
            "options": [
                "a. Silny ból brzucha/pleców, wstrząs (hipotonia) oraz tętniący guz w jamie brzusznej",
                "b. Żółtaczka, gorączka i wymioty fusowate",
                "c. Nadciśnienie tętnicze, bradykardia i zaburzenia oddechu",
                "d. Krwiomocz, ból w pachwinie i zatrzymanie moczu",
            ],
            "answer": 0,
            "explanation": "Nagły ból w jamie brzusznej promieniujący do okolicy lędźwiowo-krzyżowej, objawy wstrząsu krwotocznego i wyczuwalny tętniący opór w brzuchu wymagają natychmiastowej operacji naczyniowej.",
        },
        {
            "module": "P_W05",
            "q": "Wskaźnik kostka-ramię (ABI) poniżej 0,9 u pacjenta z bólami kończyn dolnych świadczy o:",
            "options": [
                "a. Prawidłowym krążeniu tętniczym",
                "b. Przewlekłym niedokrwieniu kończyn dolnych (zwężeniu tętnic)",
                "c. Zakrzepicy żył powierzchownych",
                "d. Niewydolności limfatycznej",
            ],
            "answer": 1,
            "explanation": "Prawidłowa wartość ABI wynosi 0,9–1,3 (1,4). Wartość poniżej 0,9 potwierdza chorobę tętnic obwodowych (niedokrwienie), a poniżej 0,4 świadczy o krytycznym niedokrwieniu.",
        },
        {
            "module": "P_W05",
            "q": "Najgroźniejszym powikłaniem ciężkiej hiperkaliemii (potas powyżej 6,5 mmol/l) wymagającym pilnego monitorowania EKG jest:",
            "options": [
                "a. Zatrzymanie moczu",
                "b. Odwodnienie hipertoniczne",
                "c. Groźne zaburzenia rytmu serca aż do zatrzymania krążenia",
                "d. Krwawienie z przewodu pokarmowego",
            ],
            "answer": 2,
            "explanation": "Wysokie stężenie potasu zaburza przewodnictwo elektryczne w mięśniu sercowym (wysokie spiczaste załamki T, poszerzenie QRS) i może w krótkim czasie doprowadzić do migotania komór lub asystolii.",
        },
        {
            "module": "P_W05",
            "q": "Który rodzaj wstrząsu rozwija się w wyniku masywnej utraty krwi lub płynów ustrojowych (np. krwotok, rozległe oparzenia)?",
            "options": [
                "a. Wstrząs kardiogenny",
                "b. Wstrząs hipowolemiczny",
                "c. Wstrząs anafilaktyczny",
                "d. Wstrząs neurogenny",
            ],
            "answer": 1,
            "explanation": "Wstrząs hipowolemiczny jest skutkiem krytycznego zmniejszenia objętości krwi krążącej (krwotok, oparzenia, masywne wymioty lub biegunki), prowadzącego do spadku rzutu serca i hipoperfuzji tkanek.",
        },
        {
            "module": "P_W05",
            "q": "Które postępowanie ma kluczowe znaczenie w zapobieganiu zakażeniom miejsca operowanego (ZMO)?",
            "options": [
                "a. Rutynowe przedłużanie profilaktyki antybiotykowej przez 7 dni po operacji czystej",
                "b. Golenie pola operacyjnego żyletką wieczorem przed zabiegiem",
                "c. Codzienne profilaktyczne płukanie rany czystej wodą utlenioną",
                "d. Utrzymanie normotermii śródoperacyjnej, właściwa antyseptyka skóry i podanie antybiotyku profilaktycznego w odpowiednim czasie",
            ],
            "answer": 3,
            "explanation": "Skuteczna profilaktyka ZMO opiera się na podaniu antybiotyku 30–60 min przed nacięciem, antyseptyce skóry, strzyżeniu (nie goleniu) tuż przed zabiegiem, normotermii i kontroli glikemii.",
        },
        {
            "module": "P_W05",
            "q": "Powikłaniem choroby wrzodowej żołądka lub dwunastnicy wymagającym natychmiastowej interwencji chirurgicznej jest:",
            "options": [
                "a. Perforacja (przedziurawienie) wrzodu z rozlanym zapaleniem otrzewnej",
                "b. Zgaga po obfitym posiłku",
                "c. Łagodne odbijanie",
                "d. Przejściowy spadek apetytu",
            ],
            "answer": 0,
            "explanation": "Perforacja ściany żołądka lub dwunastnicy powoduje przedostanie się kwaśnej treści do jamy otrzewnej, wywołując nagły, przeszywający ból i zapalenie otrzewnej wymagające pilnej operacji.",
        },
        {
            "module": "P_W05",
            "q": "W leczeniu chirurgicznym choroby wieńcowej skrót CABG oznacza:",
            "options": [
                "a. Wszczepienie stymulatora serca",
                "b. Wymianę zastawki aortalnej",
                "c. Pomostowanie aortalno-wieńcowe (wszczepienie by-passów)",
                "d. Przezskórną ablację ogniska arytmii",
            ],
            "answer": 2,
            "explanation": "CABG (Coronary Artery Bypass Grafting) polega na utworzeniu pomostów naczyniowych omijających zwężone odcinki tętnic wieńcowych w celu poprawy ukrwienia mięśnia sercowego.",
        },
        {
            "module": "P_W05",
            "q": "Gwałtownie rozwijająca się hiponatremia (stężenie sodu poniżej 135 mmol/l) grozi przede wszystkim:",
            "options": [
                "a. Natychmiastowym zawałem mięśnia sercowego",
                "b. Obrzękiem mózgu, drgawkami i zaburzeniami świadomości",
                "c. Kamicą żółciową",
                "d. Odmą opłucnową",
            ],
            "answer": 1,
            "explanation": "Nagły spadek osmolalności osocza w ostrej hiponatremii powoduje przemieszczanie się wody do komórek mózgu, co prowadzi do obrzęku mózgu, splątania, drgawek i śpiączki.",
        },
        # P_W09 (10 pytań)
        {
            "module": "P_W09",
            "q": "Zgodnie z wytycznymi protokołu ERAS pacjent bez zaburzeń opróżniania żołądka może spożywać posiłki stałe najpóźniej na:",
            "options": [
                "a. 24 godziny przed operacją",
                "b. 12 godzin przed operacją",
                "c. 6 godzin przed operacją",
                "d. 1 godzinę przed operacją",
            ],
            "answer": 2,
            "explanation": "Protokół ERAS znosi wielogodzinne głodzenie od północy – posiłek stały jest bezpieczny do 6 godzin przed indukcją znieczulenia.",
        },
        {
            "module": "P_W09",
            "q": "Klarowne płyny (np. wodę lub napój bogatowęglowodanowy) zgodnie z ERAS pacjent może pić najpóźniej na:",
            "options": [
                "a. 2 godziny przed indukcją znieczulenia",
                "b. 6 godzin przed indukcją znieczulenia",
                "c. 12 godzin przed indukcją znieczulenia",
                "d. 18 godzin przed indukcją znieczulenia",
            ],
            "answer": 0,
            "explanation": "Klarowne płyny szybko opuszczają żołądek, dlatego podawanie ich do 2 godzin przed znieczuleniem nie zwiększa ryzyka aspiracji, a zmniejsza pragnienie, lęk i odwodnienie.",
        },
        {
            "module": "P_W09",
            "q": "Jakie jest stanowisko protokołu ERAS wobec rutynowego mechanicznego przygotowania jelita przed większością planowych zabiegów brzusznych?",
            "options": [
                "a. Jest obowiązkowe u każdego pacjenta",
                "b. Odradza się jego rutynowe stosowanie, ponieważ powoduje odwodnienie i zaburzenia elektrolitowe",
                "c. Należy je rozpoczynać 5 dni przed operacją",
                "d. Zastępuje ono profilaktykę antybiotykową",
            ],
            "answer": 1,
            "explanation": "Rutynowe przeczyszczanie jelit przed operacją nie zmniejsza odsetka zakażeń ani nieszczelności zespoleń w większości zabiegów, a wywołuje odwodnienie, zaburzenia elektrolitowe i nasila stres metaboliczny.",
        },
        {
            "module": "P_W09",
            "q": "W celu ograniczenia pooperacyjnej niedrożności porażennej jelit oraz działań niepożądanych opioidów protokół ERAS zaleca:",
            "options": [
                "a. Podawanie wyłącznie dużych dawek morfiny dożylnie",
                "b. Całkowite powstrzymanie się od leków przeciwbólowych w pierwszej dobie",
                "c. Utrzymywanie pacjenta w głębokiej sedacji przez 48 godzin",
                "d. Analgezję multimodalną z ograniczaniem opioidów i wykorzystaniem znieczuleń regionalnych",
            ],
            "answer": 3,
            "explanation": "Analgezja multimodalna łączy leki o różnych mechanizmach działania (np. paracetamol, NLPZ, blokady regionalne/ZZO), co zapewnia skuteczną kontrolę bólu przy minimalizacji opioidów hamujących perystaltykę.",
        },
        {
            "module": "P_W09",
            "q": "Utrzymywanie normotermii śródoperacyjnej (temperatura głęboka powyżej 36°C) w protokole ERAS jest ważne, ponieważ hipotermia:",
            "options": [
                "a. Przyspiesza gojenie zespolenia jelitowego",
                "b. Zwiększa ryzyko zakażenia rany, zaburzeń krzepnięcia (krwawienia) i powikłań sercowych",
                "c. Nie ma wpływu na wyniki leczenia",
                "d. Zmniejsza ryzyko powikłań oddechowych",
            ],
            "answer": 1,
            "explanation": "Niezamierzona hipotermia śródoperacyjna upośledza funkcję płytek krwi i odpowiedź immunologiczną, nasilając krwawienie, ryzyko zakażeń miejsca operowanego oraz obciążenie układu krążenia.",
        },
        {
            "module": "P_W09",
            "q": "Kiedy zgodnie z założeniami protokołu ERAS należy rozpocząć wczesne uruchamianie (mobilizację) pacjenta po zabiegu?",
            "options": [
                "a. Już w dobie operacji (doba „0”) oraz stopniowo zwiększać aktywność od 1. doby pooperacyjnej",
                "b. Dopiero w 4. dobie pooperacyjnej",
                "c. Wyłącznie po usunięciu szwów skórnych",
                "d. Dopiero po powrocie pełnego wypróżnienia",
            ],
            "answer": 0,
            "explanation": "Wczesne uruchamianie już w dniu zabiegu zmniejsza ryzyko powikłań zakrzepowo-zatorowych i płucnych, przyspiesza powrót perystaltyki oraz zapobiega utracie masy mięśniowej.",
        },
        {
            "module": "P_W09",
            "q": "W ramach protokołu ERAS gospodarka płynowa śród- i pooperacyjna powinna być ukierunkowana na:",
            "options": [
                "a. Agresywne przewodnienie pacjenta krystaloidami „na zapas”",
                "b. Całkowite wykluczenie płynów dożylnych podczas zabiegu",
                "c. Utrzymanie normowolemii (zbilansowany bilans płynowy bez przeładowania płynami)",
                "d. Podawanie wyłącznie roztworu 5% glukozy",
            ],
            "answer": 2,
            "explanation": "Zarówno hipowolemia, jak i nadmierna podaż płynów (przewodnienie) szkodzą pacjentowi – hiperwolemia powoduje obrzęk tkanek (w tym ściany jelita), opóźnia powrót perystaltyki i utrudnia gojenie zespoleń.",
        },
        {
            "module": "P_W09",
            "q": "Jakie jest zalecenie protokołu ERAS dotyczące rutynowego pozostawiania drenów w jamie otrzewnej po planowych zabiegach brzusznych?",
            "options": [
                "a. Należy zawsze zakładać co najmniej dwa dreny na minimum 7 dni",
                "b. Dreny całkowicie zapobiegają nieszczelności zespolenia",
                "c. Drenaż jest obowiązkowy po każdej laparoskopii",
                "d. Należy unikać rutynowego drenażu, gdyż nie zmniejsza on ryzyka nieszczelności, a nasila ból i ogranicza mobilizację",
            ],
            "answer": 3,
            "explanation": "Badania wykazały, że rutynowy drenaż jamy otrzewnej po planowych resekcjach jelita nie poprawia wyników leczenia, a zwiększa dyskomfort pacjenta, ryzyko infekcji wstępującej i utrudnia wczesne uruchamianie.",
        },
        {
            "module": "P_W09",
            "q": "Kiedy według protokołu ERAS zaleca się wdrożenie żywienia doustnego po większości planowych operacji brzusznych?",
            "options": [
                "a. Dopiero po 5 dniach od zabiegu",
                "b. Wczesne podawanie płynów już kilka godzin po zabiegu i wczesne włączenie diety doustnej (w 1. dobie), jeśli brak przeciwwskazań",
                "c. Wyłącznie po wykonaniu kontrolnej gastroskopii",
                "d. Dopiero po wypisie pacjenta ze szpitala",
            ],
            "answer": 1,
            "explanation": "Wczesne karmienie doustne stymuluje perystaltykę, wspiera barierę jelitową, zmniejsza ryzyko powikłań infekcyjnych i nie zwiększa ryzyka rozejścia się zespolenia.",
        },
        {
            "module": "P_W09",
            "q": "Jakie znaczenie w protokole ERAS ma szczegółowa edukacja przedoperacyjna pacjenta?",
            "options": [
                "a. Redukuje lęk, poprawia współpracę w zakresie mobilizacji i żywienia oraz skraca czas hospitalizacji",
                "b. Jest zbędna, ponieważ nasila stres przed operacją",
                "c. Zastępuje pisemną zgodę na zabieg operacyjny",
                "d. Dotyczy wyłącznie pacjentów w wieku dziecięcym",
            ],
            "answer": 0,
            "explanation": "Świadomy pacjent zna kolejne etapy rekonwalescencji (wczesne wstawanie, ćwiczenia oddechowe, kontrola bólu), dzięki czemu aktywnie uczestniczy w procesie zdrowienia.",
        },
        # P_W10 (10 pytań)
        {
            "module": "P_W10",
            "q": "Który narząd jamy brzusznej ulega uszkodzeniu najczęściej w wyniku tępych urazów brzucha (np. wypadki komunikacyjne)?",
            "options": [
                "a. Trzustka",
                "b. Śledziona",
                "c. Żołądek",
                "d. Pęcherzyk żółciowy",
            ],
            "answer": 1,
            "explanation": "Śledziona (tuż przed wątrobą) jest najczęściej uszkadzanym narządem w tępych urazach brzucha ze względu na bogate unaczynienie i delikatną strukturę miąższu.",
        },
        {
            "module": "P_W10",
            "q": "„Deskowaty brzuch” (wzmożona obrona mięśniowa powłok) oraz brak perystaltyki są klasycznymi objawami:",
            "options": [
                "a. Niepowikłanej kamicy nerkowej",
                "b. Zespołu jelita drażliwego",
                "c. Rozlanego zapalenia otrzewnej",
                "d. Łagodnego nieżytu żołądka",
            ],
            "answer": 2,
            "explanation": "Odruchowe, silne napięcie mięśni powłok brzusznych (obrona mięśniowa) oraz porażenie perystaltyki świadczą o ostrym, rozlanym zapaleniu otrzewnej wymagającym pilnego leczenia chirurgicznego.",
        },
        {
            "module": "P_W10",
            "q": "W przypadku wytrzewienia (wypadnięcia pętli jelitowych poza jamę brzuszną przez ranę) prawidłowym postępowaniem doraźnym jest:",
            "options": [
                "a. Natychmiastowe wepchnięcie jelit z powrotem do jamy brzusznej",
                "b. Założenie ciasnej opaski uciskowej bezpośrednio na pętle jelit",
                "c. Podanie doustne płynów i obserwacja",
                "d. Osłonięcie jelit jałowym opatrunkiem zwilżonym ciepłym 0,9% NaCl bez ich odprowadzania i pilny transport na blok",
            ],
            "answer": 3,
            "explanation": "Wytrzewionych jelit nie wolno odprowadzać na miejscu zdarzenia (ryzyko masywnego zakażenia i uszkodzenia naczyń krezki). Należy je zabezpieczyć przed wysychaniem i wychłodzeniem jałowym, wilgotnym opatrunkiem.",
        },
        {
            "module": "P_W10",
            "q": "Jeżeli w ranie penetrującej brzucha tkwi ciało obce (np. nóż), w ramach wstępnego zaopatrzenia należy:",
            "options": [
                "a. Ustabilizować ciało obce w ranie opatrunkiem i usunąć je dopiero w warunkach sali operacyjnej",
                "b. Jak najszybciej wyjąć przedmiot i założyć opatrunek uciskowy",
                "c. Poruszać przedmiotem, aby ocenić głębokość uszkodzenia",
                "d. Ułożyć pacjenta płasko na brzuchu",
            ],
            "answer": 0,
            "explanation": "Tkwiące w ranie ciało obce może tamponować uszkodzone duże naczynie krwionośne. Jego usunięcie poza blokiem operacyjnym grozi gwałtownym, niemożliwym do opanowania krwotokiem.",
        },
        {
            "module": "P_W10",
            "q": "Najczęstszą przyczyną krwawienia z górnego odcinka przewodu pokarmowego jest:",
            "options": [
                "a. Uchyłek Meckela",
                "b. Choroba wrzodowa żołądka i dwunastnicy",
                "c. Guzki krwawnicze odbytu",
                "d. Zapalenie wyrostka robaczkowego",
            ],
            "answer": 1,
            "explanation": "Wrzody trawienne żołądka i dwunastnicy odpowiadają za około połowę wszystkich przypadków krwawień z górnego odcinka przewodu pokarmowego (kolejne częste przyczyny to nadżerki i żylaki przełyku).",
        },
        {
            "module": "P_W10",
            "q": "Który obraz kliniczny jest najbardziej typowy dla ostrego zapalenia trzustki (OZT)?",
            "options": [
                "a. Bezbolesna żółtaczka narastająca przez kilka miesięcy",
                "b. Ból zlokalizowany wyłącznie w lewym podbrzuszu ustępujący po wypróżnieniu",
                "c. Nagły, silny ból w nadbrzuszu o charakterze opasującym, promieniujący do pleców, z nudnościami i wymiotami",
                "d. Wyłącznie kaszel, krwioplucie i ból opłucnowy",
            ],
            "answer": 2,
            "explanation": "W OZT dominuje gwałtowny, bardzo silny, opasujący ból w nadbrzuszu promieniujący do kręgosłupa, połączony z uporczywymi wymiotami, które nie przynoszą ulgi, oraz wysoką aktywnością lipazy/amylazy.",
        },
        {
            "module": "P_W10",
            "q": "Dwuczasowe pęknięcie śledziony polega na tym, że:",
            "options": [
                "a. Pacjent posiada dwie niezależne śledziony",
                "b. Krwotok ustępuje samoistnie po dwóch godzinach od urazu",
                "c. Uszkodzeniu ulega najpierw wątroba, a w drugiej kolejności śledziona",
                "d. Początkowo powstaje krwiak podtorebkowy z niewielkimi objawami, a po dniach lub tygodniach torebka pęka, wywołując gwałtowny krwotok",
            ],
            "answer": 3,
            "explanation": "Nienaruszona początkowo torebka śledziony zatrzymuje krwawienie wewnątrz narządu; gdy narastający krwiak ją rozerwie, dochodzi do nagłego wstrząsu krwotocznego nawet kilkanaście dni po pozornie łagodnym urazie.",
        },
        {
            "module": "P_W10",
            "q": "W przyłóżkowej skali qSOFA służącej do identyfikacji pacjentów z podejrzeniem zakażenia zagrożonych ciężkim przebiegiem sepsy ocenia się:",
            "options": [
                "a. Częstość oddechów ≥ 22/min, zaburzenia świadomości oraz skurczowe ciśnienie tętnicze ≤ 100 mmHg",
                "b. Temperaturę ciała, leukocytozę i stężenie CRP",
                "c. Tętno, saturację i diurezę godzinową",
                "d. Glikemię, stężenie potasu i sodu",
            ],
            "answer": 0,
            "explanation": "Skala qSOFA (quick SOFA) obejmuje trzy proste parametry kliniczne: przyspieszony oddech (≥ 22/min), zmieniony stan świadomości (GCS poniżej 15) i niskie ciśnienie skurczowe (≤ 100 mmHg). Wynik ≥ 2 pkt wskazuje na wysokie ryzyko.",
        },
        {
            "module": "P_W10",
            "q": "Bolesność uciskowa w punkcie McBurneya, typowa dla ostrego zapalenia wyrostka robaczkowego, zlokalizowana jest w:",
            "options": [
                "a. Prawym podżebrzu",
                "b. Prawym dole biodrowym (w 1/3 odległości od kolca biodrowego przedniego górnego do pępka)",
                "c. Lewym dole biodrowym",
                "d. Okolicy nadłonowej w linii pośrodkowej",
            ],
            "answer": 1,
            "explanation": "Punkt McBurneya odpowiada typowemu rzutowi podstawy wyrostka robaczkowego w prawym dole biodrowym. Często ból zaczyna się rozlanie w okolicy pępka, a po kilku godzinach wędruje właśnie w ten obszar.",
        },
        {
            "module": "P_W10",
            "q": "Pentada Reynoldsa w ciężkim, ropnym zapaleniu dróg żółciowych obejmuje triadę Charcota (ból, gorączka, żółtaczka) poszerzoną dodatkowo o:",
            "options": [
                "a. Krwiomocz i obrzęki kończyn dolnych",
                "b. Kaszel i krwioplucie",
                "c. Wstrząs (hipotonię) oraz zaburzenia świadomości",
                "d. Zaparcia i smoliste stolce",
            ],
            "answer": 2,
            "explanation": "Pojawienie się hipotonii (wstrząsu septycznego) oraz zaburzeń świadomości obok triady Charcota (pentada Reynoldsa) oznacza ciężkie zakażenie dróg żółciowych wymagające natychmiastowego odbarczenia (np. ECPW) i antybiotykoterapii.",
        },
        # P_W11 (10 pytań)
        {
            "module": "P_W11",
            "q": "W strategii leczenia ran przewlekłych akronim TIME oznacza kolejno:",
            "options": [
                "a. Opracowanie tkanek martwiczych (T), kontrolę infekcji/zapalenia (I), równowagę wilgoci (M), pielęgnację brzegów rany (E)",
                "b. Temperaturę, ciśnienie, tętno i natężenie bólu",
                "c. Wyłączne stosowanie opatrunków suchych z gazy",
                "d. Rodzaj szwów chirurgicznych i termin ich zdjęcia",
            ],
            "answer": 0,
            "explanation": "Koncepcja TIME (Tissue, Infection/Inflammation, Moisture, Edge) porządkuje nowoczesne leczenie ran w środowisku wilgotnym: oczyszczenie łożyska, walkę z biofilmem/zakażeniem, kontrolę wysięku i stymulację naskórkowania brzegów.",
        },
        {
            "module": "P_W11",
            "q": "Zgodnie z regułą dziewiątek Wallace’a u osoby dorosłej powierzchnia jednej całej kończyny górnej stanowi około:",
            "options": [
                "a. 1% powierzchni ciała",
                "b. 18% powierzchni ciała",
                "c. 9% powierzchni ciała",
                "d. 36% powierzchni ciała",
            ],
            "answer": 2,
            "explanation": "W regule dziewiątek u dorosłych: głowa i szyja = 9%, każda kończyna górna = 9%, każda kończyna dolna = 18%, przód tułowia = 18%, tył tułowia = 18%, krocze = 1%.",
        },
        {
            "module": "P_W11",
            "q": "Oparzenie II stopnia (pośredniej grubości skóry) charakteryzuje się typowo obecnością:",
            "options": [
                "a. Wyłącznie zaczerwienienia (rumienia) bez pęcherzy",
                "b. Pęcherzy wypełnionych płynem surowiczym oraz silnego bólu",
                "c. Zwęglenia tkanek obejmującego mięśnie i kości",
                "d. Całkowitego braku czucia bólu i suchej, woskowej, twardej skóry",
            ],
            "answer": 1,
            "explanation": "W oparzeniu II stopnia uszkodzony zostaje naskórek i część skóry właściwej – tworzą się pęcherze, a podrażnienie odsłoniętych zakończeń nerwowych powoduje silny ból (w III stopniu zakończenia nerwowe są zniszczone, więc rana jest niebolesna).",
        },
        {
            "module": "P_W11",
            "q": "Prawidłowa pierwsza pomoc w świeżym oparzeniu termicznym obejmuje:",
            "options": [
                "a. Posmarowanie rany masłem, białkiem jajka lub tłustym kremem",
                "b. Przekłucie wszystkich pęcherzy i obłożenie rany kostkami lodu",
                "c. Oderwanie wtopionej w skórę odzieży",
                "d. Schładzanie oparzonego miejsca chłodną (letnią, ok. 15–20°C) bieżącą wodą przez 15–20 minut i założenie jałowego opatrunku",
            ],
            "answer": 3,
            "explanation": "Chłodna (nie lodowata) woda zatrzymuje wnikanie ciepła w głąb tkanek, zmniejsza obrzęk i ból. Nie wolno przekłuwać pęcherzy, stosować tłuszczów ani odrywać wtopionej odzieży.",
        },
        {
            "module": "P_W11",
            "q": "W postępowaniu doraźnym u pacjenta z miejscowym odmrożeniem kończyny należy:",
            "options": [
                "a. Energicznie nacierać odmrożoną skórę śniegiem",
                "b. Podać pacjentowi alkohol w celu rozszerzenia naczyń",
                "c. Stopniowo ogrzewać odmrożoną część ciała (np. kąpiel wodna ok. 37–40°C) i chronić przed ponownym zamarznięciem",
                "d. Przyłożyć bezpośrednio gorący termofor o temperaturze 70°C",
            ],
            "answer": 2,
            "explanation": "Nacieranie śniegiem uszkadza kruche tkanki z kryształkami lodu, a bezpośrednie gorąco grozi dodatkowym oparzeniem nieczułej skóry. Bezpieczne jest kontrolowane ogrzewanie w ciepłej wodzie i ochrona przed ponownym zamrożeniem.",
        },
        {
            "module": "P_W11",
            "q": "Która metoda leczenia żywieniowego jest metodą z wyboru, gdy przewód pokarmowy chorego jest sprawny, ale pacjent nie może jeść doustnie?",
            "options": [
                "a. Żywienie dojelitowe (enteralne – przez zgłębnik lub przetokę odżywczą)",
                "b. Całkowite żywienie pozajelitowe przez cewnik centralny",
                "c. Wyłącznie dożylna podaż 0,9% NaCl",
                "d. Wstrzymanie żywienia na 14 dni",
            ],
            "answer": 0,
            "explanation": "Zgodnie z zasadą „jeśli jelito działa, użyj go”, żywienie dojelitowe jest bardziej fizjologiczne, utrzymuje integralność błony śluzowej jelit, zmniejsza ryzyko sepsy i jest tańsze niż żywienie pozajelitowe.",
        },
        {
            "module": "P_W11",
            "q": "Które narzędzie służy w polskich szpitalach do obowiązkowej przesiewowej oceny stanu odżywienia pacjenta przy przyjęciu?",
            "options": [
                "a. Skala Apgar",
                "b. Skala NRS 2002 lub SGA",
                "c. Skala Braden",
                "d. Skala Norton",
            ],
            "answer": 1,
            "explanation": "W Polsce rozporządzenie wymaga przesiewowej oceny stanu odżywienia przy przyjęciu za pomocą skali NRS 2002 lub SGA (skale Braden i Norton służą do oceny ryzyka odleżyn).",
        },
        {
            "module": "P_W11",
            "q": "Gojenie rany przez ziarninowanie (per secundam intentionem) występuje najczęściej w ranach:",
            "options": [
                "a. Czystych ranach ciętych zszytych pierwotnie",
                "b. Powierzchownych otarciach naskórka",
                "c. Nakłuciach po pobraniu krwi żylnej",
                "d. Zakażonych, z dużym ubytkiem tkanek lub martwicą, których brzegów nie można zbliżyć",
            ],
            "answer": 3,
            "explanation": "Gdy brzegów rany nie da się zbliżyć (ubytek tkanek, oparzenie, zakażenie), dno rany wypełnia się stopniowo bogatounaczynioną ziarniną, co trwa dłużej i pozostawia szerszą bliznę.",
        },
        {
            "module": "P_W11",
            "q": "Kluczowym działaniem pielęgniarskim zapobiegającym pooperacyjnej niedodmie i zapaleniu płuc u pacjenta po operacji brzusznej jest:",
            "options": [
                "a. Długotrwałe leżenie płasko bez zmiany pozycji",
                "b. Ograniczenie podaży płynów do 500 ml na dobę",
                "c. Gimnastyka oddechowa, skuteczne leczenie bólu, wspomaganie kaszlu ze stabilizacją rany oraz wczesne uruchamianie",
                "d. Rutynowe podawanie leków przeciwkaszlowych",
            ],
            "answer": 2,
            "explanation": "Ból rany brzusznej powoduje spłycenie oddechu i hamowanie kaszlu, co sprzyja zaleganiu wydzieliny i niedodmie. Skuteczna analgezja, ćwiczenia oddechowe i uruchamianie otwierają pęcherzyki płucne.",
        },
        {
            "module": "P_W11",
            "q": "Rozejście się wszystkich warstw rany pooperacyjnej brzucha (łącznie z powięzią i otrzewną) z wydostaniem się jelit na zewnątrz nazywa się:",
            "options": [
                "a. Ewisceracją (wytrzewieniem pooperacyjnym)",
                "b. Ziarninowaniem",
                "c. Keloidem (bliznowcem)",
                "d. Maceracją naskórka",
            ],
            "answer": 0,
            "explanation": "Ewisceracja (wytrzewienie) to ciężkie powikłanie gojenia rany po laparotomii wymagające natychmiastowego zabezpieczenia jelit wilgotnym jałowym opatrunkiem i pilnej reoperacji.",
        },
        # P_W14 (10 pytań)
        {
            "module": "P_W14",
            "q": "Pacjent po urazie głowy otwiera oczy na polecenie słowne (3 pkt), jest splątany słownie (4 pkt) i lokalizuje bodziec bólowy (5 pkt). Jaki jest jego wynik w skali Glasgow (GCS)?",
            "options": [
                "a. 10 pkt",
                "b. 12 pkt",
                "c. 14 pkt",
                "d. 8 pkt",
            ],
            "answer": 1,
            "explanation": "Wynik w skali GCS jest sumą punktów z trzech kategorii: otwieranie oczu (3) + reakcja słowna (4) + reakcja ruchowa (5) = 12 pkt (umiarkowany uraz mózgu).",
        },
        {
            "module": "P_W14",
            "q": "Wynik 8 punktów lub mniej w skali Glasgow (GCS ≤ 8) u pacjenta po urazie czaszkowo-mózgowym oznacza ciężki uraz i jest wskazaniem do:",
            "options": [
                "a. Wypisania pacjenta do domu pod opiekę rodziny",
                "b. Wykonania wyłącznie zdjęcia RTG czaszki",
                "c. Zabezpieczenia drożności dróg oddechowych poprzez intubację dotchawiczą",
                "d. Podania doustnych leków przeciwbólowych",
            ],
            "answer": 2,
            "explanation": "Przy GCS ≤ 8 pacjent znajduje się w śpiączce i traci odruchy obronne dróg oddechowych, co grozi niedrożnością, zachłyśnięciem i hipoksją – obowiązuje zasada wczesnej intubacji.",
        },
        {
            "module": "P_W14",
            "q": "Triada Cushinga (wzrost ciśnienia tętniczego, bradykardia, zaburzenia rytmu oddechowego) jest groźnym objawem:",
            "options": [
                "a. Wstrząsu hipowolemicznego",
                "b. Hipoglikemii",
                "c. Znieczulenia podpajęczynówkowego",
                "d. Znacznego wzrostu ciśnienia śródczaszkowego (ciasnoty śródczaszkowej) i ryzyka wgłobienia mózgu",
            ],
            "answer": 3,
            "explanation": "Triada Cushinga to późny, alarmowy odruch pnia mózgu w odpowiedzi na krytycznie wysokie ciśnienie śródczaszkowe (ICP) i zagrażające wgłobienie mózgu.",
        },
        {
            "module": "P_W14",
            "q": "Zjawisko tzw. „okresu przejaśnienia” (chwilowa poprawa świadomości po urazie głowy, a następnie nagłe pogorszenie i śpiączka) jest najbardziej charakterystyczne dla:",
            "options": [
                "a. Krwiaka nadtwardówkowego",
                "b. Wstrząśnienia mózgu",
                "c. Przewlekłego krwiaka podtwardówkowego",
                "d. Złamania kości nosa",
            ],
            "answer": 0,
            "explanation": "Krwiak nadtwardówkowy (najczęściej z uszkodzenia tętnicy oponowej środkowej) szybko narasta między kością czaszki a oponą twardą, powodując klasyczny obraz 'lucid interval' przed gwałtownym uciskiem mózgu.",
        },
        {
            "module": "P_W14",
            "q": "Objaw „okularowy” (krwiaki wokół obu oczodołów) oraz wyciek płynu mózgowo-rdzeniowego z nosa lub ucha po urazie głowy wskazują na:",
            "options": [
                "a. Zapalenie zatok przynosowych",
                "b. Złamanie podstawy czaszki",
                "c. Izolowane uszkodzenie nerwu twarzowego",
                "d. Powierzchowną ranę skóry głowy",
            ],
            "answer": 1,
            "explanation": "Krwiak okularowy, objaw Battle’a (zasinienie za uchem) oraz płynotok nosowy lub uszny są klasycznymi objawami złamania podstawy czaszki (przeciwwskazanie do zakładania zgłębnika przez nos).",
        },
        {
            "module": "P_W14",
            "q": "Wstrząs rdzeniowy (neurogenny) po wysokim urazie rdzenia kręgowego odróżnia się od wstrząsu hipowolemicznego typowo tym, że występują w nim:",
            "options": [
                "a. Wysokie ciśnienie tętnicze i tachykardia",
                "b. Bardzo zimna, blada skóra i silna tachykardia",
                "c. Hipotonia (spadek ciśnienia) z towarzyszącą bradykardią oraz ciepłą, suchą skórą poniżej uszkodzenia",
                "d. Brak jakichkolwiek zaburzeń czucia i ruchu",
            ],
            "answer": 2,
            "explanation": "Przerwanie dróg współczulnych w rdzeniu powoduje rozszerzenie naczyń (hipotonia i ciepła skóra) przy przewadze układu przywspółczulnego (bradykardia), w przeciwieństwie do tachykardii i zimnej skóry we wstrząsie krwotocznym.",
        },
        {
            "module": "P_W14",
            "q": "Prawidłowe zabezpieczenie odciętej części ciała (amputatu, np. palca) po amputacji urazowej przed transportem polega na:",
            "options": [
                "a. Wrzuceniu amputatu bezpośrednio do pojemnika z lodem lub wodą",
                "b. Zanurzeniu amputatu w alkoholu etylowym",
                "c. Zamrożeniu amputatu w temperaturze -18°C",
                "d. Owinięciu w jałową gazę zwilżoną 0,9% NaCl, włożeniu do szczelnego worka i dopiero ten worek umieszczeniu w pojemniku z wodą i lodem",
            ],
            "answer": 3,
            "explanation": "Amputat musi być chłodzony (ok. 4°C), ale nie może mieć bezpośredniego kontaktu z lodem ani wodą, ponieważ odmrożenie lub obrzęk tkanek uniemożliwiają późniejszą replantację.",
        },
        {
            "module": "P_W14",
            "q": "W znieczuleniu zewnątrzoponowym (w odróżnieniu od podpajęczynówkowego) środek miejscowo znieczulający podaje się:",
            "options": [
                "a. Do przestrzeni przed oponą twardą (bez jej nakłuwania), co pozwala też założyć cewnik do ciągłej analgezji",
                "b. Bezpośrednio do płynu mózgowo-rdzeniowego po przebiciu opony twardej",
                "c. Wyłącznie dożylnie",
                "d. Wziewnie przez maskę krtaniową",
            ],
            "answer": 0,
            "explanation": "W znieczuleniu zewnątrzoponowym nie nakłuwa się opony twardej – lek deponuje się w przestrzeni zewnątrzoponowej, a wprowadzony cewnik umożliwia przedłużone leczenie bólu pooperacyjnego.",
        },
        {
            "module": "P_W14",
            "q": "W bezpośrednim okresie po wybudzeniu ze znieczulenia ogólnego na sali wybudzeń priorytetem nadzoru pielęgniarskiego jest monitorowanie:",
            "options": [
                "a. Wyłącznie masy ciała pacjenta",
                "b. Drożności dróg oddechowych, oddechu (SpO2), krążenia (RR, HR), świadomości, bólu i krwawienia z rany",
                "c. Wyłącznie perystaltyki jelit",
                "d. Wyłącznie zdolności samodzielnego chodzenia po schodach",
            ],
            "answer": 1,
            "explanation": "Pierwsze godziny po znieczuleniu ogólnym niosą największe ryzyko resztkowego działania leków (depresja oddechowa, niedrożność dróg oddechowych), zaburzeń hemodynamicznych oraz wczesnego krwawienia pooperacyjnego.",
        },
        {
            "module": "P_W14",
            "q": "Która skala służy do oceny ryzyka operacyjnego związanego ze stanem ogólnym pacjenta przed znieczuleniem?",
            "options": [
                "a. Skala Aldrete’a",
                "b. Skala Mallampatiego",
                "c. Skala ASA (American Society of Anesthesiologists)",
                "d. Skala Capriniego",
            ],
            "answer": 2,
            "explanation": "Skala ASA (stopnie I–VI) klasyfikuje stan fizyczny pacjenta przed zabiegiem. Skala Aldrete’a służy do oceny wybudzenia, Mallampatiego – trudności intubacji, a Capriniego – ryzyka zakrzepicy.",
        },
    ],
}


COMBINED_LABEL = "Połącz oba testy (duży egzamin)"
TEST_OPTIONS = list(TESTS.keys()) + [COMBINED_LABEL]


def get_test_questions(test_name):
    if test_name == COMBINED_LABEL:
        all_q = []
        for q_list in TESTS.values():
            all_q.extend(q_list)
        return all_q
    return TESTS[test_name]


def start_quiz(test_name, selected_modules, shuffle):
    pool = [
        q for q in get_test_questions(test_name) if q["module"] in selected_modules
    ]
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
        options=TEST_OPTIONS,
    )

    st.divider()
    st.header("Ustawienia")
    available_questions = get_test_questions(selected_test)
    test_modules = sorted(list({q["module"] for q in available_questions}))
    selected_modules = st.multiselect(
        "Wybierz efekty (moduły):",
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
            st.warning("Wybierz przynajmniej jeden efekt.")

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
