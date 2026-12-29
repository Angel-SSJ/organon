defmodule Wordstat.Formatter do
  def render(pairs) do
    pairs
    |> Enum.map(fn {word, c} -> "#{String.pad_trailing(word, 12)} #{c}" end)
    |> Enum.join("\n")
  end
end
