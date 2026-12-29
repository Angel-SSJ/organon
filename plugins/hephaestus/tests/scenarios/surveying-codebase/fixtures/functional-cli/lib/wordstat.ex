defmodule Wordstat do
  @moduledoc "Pure pipeline: text in, ranked word counts out."

  def run(text, top) do
    text
    |> Wordstat.Tokenizer.tokenize()
    |> Wordstat.Counter.count()
    |> Wordstat.Counter.top(top)
    |> Wordstat.Formatter.render()
  end
end
