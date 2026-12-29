defmodule Wordstat.Tokenizer do
  def tokenize(text) do
    text
    |> String.downcase()
    |> String.split(~r/[^[:alpha:]']+/u, trim: true)
  end
end
