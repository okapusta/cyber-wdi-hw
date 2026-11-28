"""
Builds doc/rozwiazania.pdf: Polish documentation of all solved exercises.

Code and program output are taken straight from the notebooks (ex_N.ipynb),
so re-run this after re-executing a notebook:

    uv run python doc/build_doc.py

Requires xelatex (TeX Live / MacTeX) and pygments (dev dependency).
"""

import base64
import json
import shutil
import subprocess
from pathlib import Path

from pygments import highlight
from pygments.formatters import LatexFormatter
from pygments.lexers import PythonLexer

ROOT = Path(__file__).resolve().parent.parent
DOC = ROOT / "doc"
BUILD = DOC / "build"
MAX_OUTPUT_LINES = 40

# Polish text for every exercise: title, task statement, solution description.
# Optional "inputs" documents what was typed into input() when the notebook ran.
# Optional "extra" lists additional source files shown with the code.
EXERCISES = {
    1: {
        "title": "Układ N równań liniowych",
        "task": r"""
Napisać program rozwiązujący układ $N$ równań liniowych o $N$ niewiadomych. Dane wczytywane są
z pliku tekstowego: w pierwszym wierszu znajduje się liczba równań $N$, w kolejnych wierszach
współczynniki równań oraz wyraz wolny. Program powinien uwzględnić przypadki układu
nieoznaczonego i sprzecznego.
""",
        "description": r"""
Wczytywanie danych odbywa się w klasie \texttt{Ex1Reader} (plik \texttt{lib/ex1\_reader.py}).
Plik jest czytany modułem \texttt{csv} z separatorem spacji, a metoda \texttt{as\_dict()}
odczytuje z pierwszego wiersza liczbę równań $N$ i dzieli pozostałe wiersze na macierz
współczynników $A$ (wymiar $N \times N$) oraz wektor wyrazów wolnych $b$.

Sam układ $Ax = b$ rozwiązywany jest funkcją \texttt{numpy.linalg.solve}. Obliczenia
wykonywane są na liczbach zmiennoprzecinkowych, dlatego wynik jest zaokrąglany
(\texttt{np.round}) przed wypisaniem.

Dane przykładowe (plik \texttt{data/multipliers.txt}):
\begin{outbox}
\begin{Verbatim}
3
1 2 3 7
-1 2 4 6
2 1 1 13
\end{Verbatim}
\end{outbox}
""",
        "extra": ["lib/ex1_reader.py"],
    },
    2: {
        "title": "Liczby Armstronga",
        "task": r"""
Liczba Armstronga to $N$-cyfrowa liczba naturalna, która jest równa sumie swoich cyfr
podniesionych do potęgi $N$, np. $153 = 1^3 + 5^3 + 3^3$. Takich liczb jest tylko 88.
Napisać program znajdujący jak najwięcej takich liczb.
""",
        "description": r"""
Klasa \texttt{ArmstrongNumbers} sprawdza kolejne liczby naturalne, zaczynając od 1
(zero jest dodane do wyniku od razu, bo spełnia definicję). Dla każdej liczby prywatna metoda
\texttt{\_\_is\_armstrong\_number} wyznacza liczbę cyfr $p$, rozkłada liczbę na cyfry
i porównuje ją z sumą cyfr podniesionych do potęgi $p$. Przeszukiwanie kończy się,
gdy znaleziono zadaną liczbę wyników.

Jest to przeszukiwanie siłowe, więc czas działania rośnie liniowo z wartością sprawdzanych
liczb. Z tego powodu program uruchomiono dla 25 pierwszych liczb Armstronga
(największa z nich ma 7 cyfr) --- znalezienie wszystkich 88 (największa ma 39 cyfr)
tą metodą nie jest możliwe w rozsądnym czasie.
""",
    },
    3: {
        "title": "Sito Eratostenesa",
        "task": r"""
Ze zbioru liczb naturalnych z przedziału $[2, n]$ wybieramy najmniejszą liczbę i wykreślamy
wszystkie jej wielokrotności większe od niej samej, następnie powtarzamy procedurę dla
kolejnych niewykreślonych liczb. Pozostają wyłącznie liczby pierwsze. Zaimplementować
program na 3 sposoby: używając listy, słownika i tablicy z pakietu numpy, a następnie
porównać czasy działania.
""",
        "description": r"""
Klasa \texttt{Eratostenes} zawiera trzy implementacje sita, wszystkie według tego samego
schematu: wszystkie liczby od $0$ do $n$ oznaczane są jako pierwsze, $0$ i $1$ są odrzucane,
a następnie dla każdej liczby pierwszej $p \le \sqrt{n}$ wykreślane są jej wielokrotności,
zaczynając od $p^2$ (mniejsze wielokrotności zostały już wykreślone przez mniejsze liczby
pierwsze).

\begin{itemize}
  \item \textbf{Lista} --- lista wartości logicznych indeksowana liczbą.
  \item \textbf{Słownik} --- słownik \texttt{liczba $\to$ bool}.
  \item \textbf{numpy} --- tablica typu \texttt{bool}; wykreślanie wielokrotności odbywa się
        jedną operacją na wycinku tablicy (\texttt{primes[p*p::p] = False}), bez pętli
        w Pythonie.
\end{itemize}

Czas każdej metody mierzony jest funkcją \texttt{timeit.timeit} dla $n = 100\,000\,000$.
Wersja numpy jest kilkanaście razy szybsza od listy, ponieważ pętla wykreślająca wykonywana
jest w kodzie natywnym. Słownik jest najwolniejszy --- każdy dostęp wymaga obliczenia
skrótu (hash) klucza, a sam słownik zajmuje znacznie więcej pamięci niż lista.
""",
    },
    4: {
        "title": "Najdłuższe słowa w tekście",
        "task": r"""
Wczytać tekst z pliku i wypisać 20 najdłuższych słów. Podać wyniki dla \emph{Pana Tadeusza}.
""",
        "description": r"""
Tekst \emph{Pana Tadeusza} wczytywany jest z pliku \texttt{data/pantadeusz.txt} i dzielony
na słowa po białych znakach. Każde słowo jest normalizowane: klasa \texttt{BookWord}
(dziedzicząca po \texttt{str}) usuwa znaki interpunkcyjne z początku i końca słowa
(wyrażenie regularne \verb|^\W+|\verb+|+\verb|\W+$|), a następnie słowo zamieniane jest na
małe litery. Dzięki temu np. ,,Tadeusz,'' i ,,tadeusz'' traktowane są jako to samo słowo.
Myślniki wewnątrz słów są zachowywane, więc wyrazy złożone (np.
,,podkomorzy-marszałek'') liczone są jako jedno słowo.

Duplikaty usuwane są przez zamianę listy na zbiór (\texttt{set}), dla każdego słowa
zapamiętywana jest jego długość, a wynik sortowany jest malejąco według długości.
Wypisywanych jest 20 pierwszych pozycji.
""",
    },
    5: {
        "title": "Szyfr Gronsfelda",
        "task": r"""
W metodzie Gronsfelda, będącej modyfikacją szyfru Cezara, stosuje się klucz liczbowy:
kolejne litery tekstu przesuwane są o kolejne cyfry klucza. Np. dla klucza 31206 tekst
,,PROGRAMOWANIE'' daje szyfrogram ,,SSQGXDNQWGQJG''. Napisać programy szyfrujące
i deszyfrujące tekst zadanym kluczem.
""",
        "description": r"""
Klasa \texttt{Gronsfeld} przyjmuje tekst i klucz. Główną częścią jest prywatna metoda
\texttt{\_\_shift}, która przechodzi po tekście i każdą wielką literę alfabetu łacińskiego
przesuwa o kolejną cyfrę klucza (klucz powtarzany jest cyklicznie za pomocą
\texttt{itertools.cycle}). Przesunięcie wykonywane jest modulo 26, więc po literze Z
następuje znowu A. Znaki spoza alfabetu (np. spacje) przepisywane są bez zmian.

\begin{itemize}
  \item \texttt{encrypt()} przesuwa litery w przód i zwraca wynik w formie z treści
        zadania: wiersz z powtórzonym kluczem, tekst jawny i szyfrogram, podzielone
        na grupy o długości klucza.
  \item \texttt{decrypt()} pobiera ostatni wiersz (szyfrogram), usuwa spacje i przesuwa
        litery w tył o te same cyfry klucza.
\end{itemize}

Poprawność szyfrowania sprawdzana jest asercją porównującą wynik z przykładem z treści
zadania.
""",
    },
    6: {
        "title": "Graficzne rozwiązanie układu 2 równań",
        "task": r"""
Używając biblioteki matplotlib, napisać program wizualizujący graficznie rozwiązanie układu
2 równań o dwóch niewiadomych. W wersji ambitniejszej równania mają postać $ax + by = c$.
""",
        "description": r"""
Zrealizowano wersję ambitniejszą: użytkownik podaje z klawiatury współczynniki $a$, $b$, $c$
każdego z równań $ax + by = c$, oddzielone spacjami. Z współczynników budowana jest macierz
układu, a punkt przecięcia prostych wyznaczany jest funkcją \texttt{numpy.linalg.solve}.

Następnie obie proste rysowane są na wykresie w otoczeniu punktu przecięcia
($x$ w zakresie $\pm 5$ od rozwiązania). Każda prosta przekształcana jest do postaci
$y = (c - ax) / b$; jeśli $b = 0$, prosta jest pionowa ($x = c/a$) i rysowana jest funkcją
\texttt{axvline}. Punkt przecięcia zaznaczony jest na czerwono.
""",
        "inputs": ["1 2 3", "2 3 4"],
    },
    7: {
        "title": "Zagadki liczbowe (kryptarytmy)",
        "task": r"""
Napisać program rozwiązujący zagadki, w których cyfry zostały zastąpione literami A--J,
np. dla równania \texttt{ABC * BD = EFGAH} rozwiązaniem jest \texttt{623 * 29 = 18067}.
Program wczytuje z klawiatury równanie w postaci
\texttt{<liczba> <operator> <liczba> = <liczba>} (operatory \texttt{+ - * /})
i wypisuje rozwiązanie. Niektóre zagadki mogą mieć więcej rozwiązań.
""",
        "description": r"""
Równanie wczytywane jest z klawiatury i sprawdzane wyrażeniem regularnym, które wydziela
trzy słowa złożone z liter A--J oraz operator (dopuszczalne są dowolne spacje i małe litery).
Niepoprawne dane powodują zgłoszenie wyjątku \texttt{ValueError}.

Generator \texttt{solve} zbiera wszystkie różne litery występujące w równaniu i sprawdza
wszystkie przypisania różnych cyfr do liter (\texttt{itertools.permutations}). Odrzucane są
przypisania, w których liczba wielocyfrowa zaczyna się od zera. Dla pozostałych litery
zamieniane są na cyfry (\texttt{str.translate}), a funkcja \texttt{holds} sprawdza, czy
równanie jest spełnione. Dzielenie traktowane jest jako dzielenie całkowite bez reszty
(sprawdzane jest $a = b \cdot c$, co pozwala uniknąć błędów zaokrągleń).

Ponieważ \texttt{solve} jest generatorem, zwraca wszystkie rozwiązania, a nie tylko
pierwsze znalezione --- program wypisuje każde z nich oraz ich łączną liczbę.
""",
        "inputs": ["AB + C = DE"],
    },
}

PREAMBLE = r"""
\documentclass[11pt,a4paper]{article}
\usepackage{fontspec}
\usepackage{polyglossia}
\setdefaultlanguage{polish}
\setmonofont{Menlo}[Scale=0.85]
\usepackage[margin=2.5cm]{geometry}
\usepackage{xcolor}
\usepackage{graphicx}
\usepackage{fvextra}
\usepackage[hidelinks]{hyperref}

\definecolor{codebg}{RGB}{246,246,246}
\definecolor{outbg}{RGB}{235,242,250}
\fvset{breaklines=true, fontsize=\small, frame=none}
\usepackage{mdframed}
\newenvironment{codebox}{\begin{mdframed}[backgroundcolor=codebg,linewidth=0pt]}{\end{mdframed}}
\newenvironment{outbox}{\begin{mdframed}[backgroundcolor=outbg,linewidth=0pt]}{\end{mdframed}}

%PYGMENTS%

\title{Wstęp do informatyki z elementami programowania\\[0.5em]
\large Rozwiązania zadań domowych}
\author{Oskar Kapusta}
\date{\today}

\begin{document}
\maketitle
\tableofcontents
\newpage
"""


FORMATTER = LatexFormatter(
    style="default", linenos=True, verboptions="breaklines=true,numbersep=6pt"
)


def code_block(source: str) -> str:
    body = highlight(source.rstrip(), PythonLexer(), FORMATTER)
    return f"\\begin{{codebox}}\n{body}\\end{{codebox}}\n"


def output_block(text: str) -> str:
    lines = text.rstrip().splitlines()
    if len(lines) > MAX_OUTPUT_LINES:
        head = MAX_OUTPUT_LINES - 2
        skipped = len(lines) - head - 1
        lines = [*lines[:head], f"... (pominięto {skipped} wierszy) ...", lines[-1]]
    body = "\n".join(lines)
    return f"\\begin{{outbox}}\n\\begin{{Verbatim}}\n{body}\n\\end{{Verbatim}}\n\\end{{outbox}}\n"


def notebook_parts(n: int) -> tuple[list[str], list[str], list[Path]]:
    """Returns (code cells, text outputs, saved image paths) of ex_n.ipynb."""
    nb = json.loads((ROOT / f"ex_{n}.ipynb").read_text())
    code, outputs, images = [], [], []
    for cell in nb["cells"]:
        if cell["cell_type"] != "code":
            continue
        source = "".join(cell["source"]).strip()
        if source:
            code.append(source)
        for out in cell.get("outputs", []):
            if "text" in out:
                outputs.append("".join(out["text"]))
            data = out.get("data", {})
            if "image/png" in data:
                path = BUILD / f"ex{n}_{len(images)}.png"
                path.write_bytes(base64.b64decode(data["image/png"]))
                images.append(path)
            elif "text/plain" in data:
                outputs.append("".join(data["text/plain"]))
    return code, outputs, images


def section(n: int, ex: dict) -> str:
    code, outputs, images = notebook_parts(n)
    parts = [
        f"\\section{{Zadanie {n}: {ex['title']}}}\n",
        "\\subsection*{Treść zadania}\n",
        ex["task"].strip() + "\n",
        "\\subsection*{Opis rozwiązania}\n",
        ex["description"].strip() + "\n",
        "\\subsection*{Kod programu}\n",
    ]
    for extra in ex.get("extra", []):
        parts.append(f"Plik \\texttt{{{extra.replace('_', r'\_')}}}:\n")
        parts.append(code_block((ROOT / extra).read_text()))
        parts.append(f"Notatnik \\texttt{{ex\\_{n}.ipynb}}:\n")
    parts.append(code_block("\n\n".join(code)))

    parts.append("\\subsection*{Wynik działania programu}\n")
    if inputs := ex.get("inputs"):
        parts.append("Dane wprowadzone z klawiatury:\n")
        parts.append(output_block("\n".join(inputs)))
        parts.append("Wynik:\n")
    for text in outputs:
        parts.append(output_block(text))
    for img in images:
        parts.append(
            "\\begin{center}\n"
            f"\\includegraphics[width=0.75\\textwidth]{{{img.name}}}\n"
            "\\end{center}\n"
        )
    parts.append("\\newpage\n")
    return "\n".join(parts)


def main():
    BUILD.mkdir(exist_ok=True)
    preamble = PREAMBLE.replace("%PYGMENTS%", FORMATTER.get_style_defs())
    tex = preamble + "".join(section(n, ex) for n, ex in EXERCISES.items())
    tex += "\\end{document}\n"
    tex_path = BUILD / "rozwiazania.tex"
    tex_path.write_text(tex)

    # Twice so the table of contents is filled in.
    for _ in range(2):
        subprocess.run(
            ["xelatex", "-interaction=nonstopmode", "-halt-on-error", tex_path.name],
            cwd=BUILD,
            check=True,
            stdout=subprocess.DEVNULL,
        )
    shutil.copy(BUILD / "rozwiazania.pdf", DOC / "rozwiazania.pdf")
    print(f"Wrote {DOC / 'rozwiazania.pdf'}")


if __name__ == "__main__":
    main()
