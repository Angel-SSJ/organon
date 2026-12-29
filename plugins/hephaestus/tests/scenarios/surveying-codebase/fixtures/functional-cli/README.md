# wordstat

A tiny command-line tool: pipe text in, get the most frequent words out.

    mix escript.build
    echo "the cat and the hat" | ./wordstat --top 2

Output is printed to the terminal. The tool keeps no state between runs.
