defmodule Wordstat.MixProject do
  use Mix.Project

  def project do
    [
      app: :wordstat,
      version: "0.1.0",
      elixir: "~> 1.15",
      escript: [main_module: Wordstat.CLI],
      deps: []
    ]
  end

  def application do
    [extra_applications: [:logger]]
  end
end
