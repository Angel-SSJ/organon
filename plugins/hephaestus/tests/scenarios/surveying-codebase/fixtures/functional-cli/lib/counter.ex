defmodule Wordstat.Counter do
  def count(words), do: Enum.frequencies(words)

  def top(freqs, n) do
    freqs
    |> Enum.sort_by(fn {word, c} -> {-c, word} end)
    |> Enum.take(n)
  end
end
