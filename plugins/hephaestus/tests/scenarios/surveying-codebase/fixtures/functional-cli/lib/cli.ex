defmodule Wordstat.CLI do
  def main(argv) do
    {opts, _rest, _invalid} = OptionParser.parse(argv, strict: [top: :integer])
    top = Keyword.get(opts, :top, 10)

    IO.read(:stdio, :eof)
    |> Wordstat.run(top)
    |> IO.puts()
  end
end
