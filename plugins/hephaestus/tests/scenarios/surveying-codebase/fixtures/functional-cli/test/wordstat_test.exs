defmodule WordstatTest do
  use ExUnit.Case, async: true

  test "ranks by count then alphabetically" do
    assert Wordstat.run("the cat and the hat", 2) =~ "the"
    assert Wordstat.Counter.top(%{"b" => 1, "a" => 1}, 1) == [{"a", 1}]
  end

  test "tokenizer lowercases and drops punctuation" do
    assert Wordstat.Tokenizer.tokenize("Hi, HI!") == ["hi", "hi"]
  end
end
