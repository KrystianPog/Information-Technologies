# Treść zadania

W ramach zadania domowego z LaTeXa przygotowujemy rozwiązania listy zadań z ogólnouczelnianej analizy 1,
przygotowanej przez dra Mariana Gewerta oraz doc. Zbigniewa Skoczylasa.

Lista dostępna jest na stronie
  https://wmat.pwr.edu.pl/studenci/kursy-ogolnouczelniane/przykladowe-listy-zadan


lub bezpośrednio w pliku

  http://prac.im.pwr.wroc.pl/~gewert/WYNIKI/lz-am1.pdf

Podczas realizacji zadania pracujemy na jednym repozytorium, dlatego proszę dbać o jego poprawność
oraz nie psuć innym ich pracy.

Zadanie dzielimy na kilka etapów, które należy wykonać do konkretnych dat.

  - podział na grupy i wyznaczenie osoby kontaktowej w każdej z grup, termin 22 maja 2022,
  - przygotowanie fragmentu, za który odpowiedzialna jest grupa, termin 5 czerwca 2022,
  - szlify dokumentu jako całości, 12 czerwca 2022.

# Przebieg etapu 1

Wszyscy, którzy czytają tę wiadomość, pobrali już repozytoria z zadaniami. To na tym repozytorium
będziemy dalej pracować. Jeśli ktoś z grupy jeszcze nie pobrał repozytorium ti2022/zadanie_LaTeX,
osoby czytające proszone są o przypomnienie o tym kolegom i koleżankom.

Na tym etapie dzielimy się na 14 grup maksymalnie 8 osobowych.

W repozytorium znajdują się katalogi od grupa01 do grupa14. W każdym z nich znajduje się miejsce na
pliki dla konkretnej grupy. Na tym etapie najważniejszym plikiem jest sklad.md, w którym znajduje
się miejsce na wpisanie imion, nazwisk i numerów indeksów.

Aby dołączyć do którejś grupy, dogadaj się z jej członkami lub dopisz się do istniejącej grupy.
Aby łatwo wyświetlić wszystkie składy, w katalogu głównym jest skrypt sklady.sh, który możesz uruchomić
w celu wyświetlenia składów wszystkich grup.

Można dowolnie dopisywać się do grup, ale uwaga --- miejsce 8 jest domyślnie zablokowane.
Miejsce 8 można zająć dopiero wtedy, gdy we wszystkich 14 grupach jest przynamniej po 6 osób.

Po tym jak dobierzecie się w grupy, wpiszcie osobę kontaktową jako lidera grupy. Warto, aby była
to osoba mająca duże umiejętności z gita lub duże umiejętności organizacyjne. Ostatecznie wybór należy
do członków grupy. Osoba ta będzie odpowiedzialna za kontakt z prowadzącymi w sprawach związanych
z zadaniem domowym. W wypadku problemów, na przykład gdy grupa coś zepsuje, to z tą osobą można
się kontaktować. Lider grupy w ramach wynagrodzenia za zwiększone obowiązki, może wybrać jedną
kartkówkę z wykładu, z której będzie mógł odzyskać punkty.

Wszystkie dane należy wpisać do pliku sklad.md i wysłać na serwer do 22 maja 2022.

Zadaniem grupy jest ustalenie podziału obowiązków w grupie oraz koordynacja przebiegu pracy.
To, czy wszyscy w grupie wykonują commity w trakcie trwania projektu, ma wpływ na indywidualną
ocenę osób. Osoby, które nie wykonały ani jednego commitu, z definicji nie pracowały nad projektem.
Jeśli jedyny commit to dopisanie się do grupy, również nie można liczyć na dużo punktów.
Zachęcam do skorzystania z pliku ustalenia.md, w którym mogą Państwo wpisywać dowolne ustalenia
w dowolnej formie.

# Przebieg etapu 2

Rozwiązania zadań wpisz do pliku rozwiazania.tex w swoim katalogu. Plik ten nie posiada
preambuły, tylko jest załączony do głównego dokumentu za pomocą komendy \input.
Jeśli chcecie skompilować swoje rozwiązania, skompilujcie plik grupaXX.tex w katalogu
głównym repozytorium. Aby skompilować cały dokument, można skompilować plik wszystkie.tex,
który zawiera w sobie rozwiązania wszystkich grup.

Waszym celem jest stworzenie całego dokumentu, zawierającego rozwiązania wybranych przykładów
z wybranych zadań z każdej listy. Każda grupa powinna przedstawić przynajmniej 3 przykłady na
osobę (liczba podpunktów do rozwiązania zależy od liczby osób w grupie). Jeśli na liście będzie
zbyt mało podpunktów, należy dobrać podpunkty z list dodatkowych z końca dokumentu, które
zawierają przykładowe treści egzaminów. Jest to duże przedsięwzięcie, które wymaga pracy w grupie
i koordynacji, ustalania zasad i podejmowania decyzji o składzie.

Jeśli chcecie skorzystać z dodatkowych pakietów lub opcji, musicie dodać je do pliku
preambula.tex. Ale uwaga --- wprowadzając tam modyfikacje, zmieniacie pakiety wykorzystywane
przez wszystkich. Zawsze przed zmianą w pliku wszystkie.tex skontaktujcie się z innymi grupami
korzystającymi z danych funkcjonalności i dogadajcie wspólną wersję. Gdy dodajcie coś do
wszystkie.tex, warto wspomnieć o tym w pliku ustalenia.md i przykładowo dodać informację,
które grupy z danej komendy lub z danego pakietu korzystają. Pamiętajcie, że jesteście osobnymi
zespołami, ale pracującymi nad jednym produktem końcowym.

Kilka zasad, których trzymanie się ma wpływ na ocenę końcową:

  - rozwiązania zadań powinny być złożone tak, jakbyście chcieli je przeczytać
    w książce z przykładami rozwiązań, ze wszystkimi przejściami i opisami co z czego wynika,
    a nie tylko zbiór odpowiedzi,
  - rozwiązania muszą być poprawne gramatycznie i ortograficznie, dbajcie o interpunkcję,
  - rozwiązania muszą być poprawne typograficznie, unikamy omawianych na wykładzie
    błędów typograficznych,
  - całość dokumentu powinna być spójna, dogadajcie jedną formę,
  - dokument wszystkie.tex powinny się kompilować bez błędów,
  - nie dodawaj plików, które nie są potrzebne innym --- nie dodawaj plików pdf, log, aux, toc
    i temu podobnych. Aby sobie to ułatwić, zapoznaj się z przeznaczeniem pliku .gitignore,
  - nie wysyłaj na serwer nieprawidłowo połączonych commitów, dbaj o rozwiązywanie konfliktów
    we wszystkich plikach.

Etap twórczy, w którym powstają nowe rozwiązania zadań, powinien zakończyć się 5 czerwca 2022.

# Przebieg etapu 3

Ostatnie kilka dni wszystkie grupy poświęcają na szlify dokumentu, aby zadbać o spójność
dokumentu jako całości. Od tego momentu do repozytorium można wysyłać plik wszystkie.pdf.

Etap szlifów powinien zakończyć się 12 czerwca 2022.

Powodzenia!