require_relative "lib/crawlora/sportskeeda/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-sportskeeda"
  spec.version = Crawlora::Sportskeeda::VERSION
  spec.summary = "Sportskeeda API client for Crawlora (48 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Sportskeeda API. Access sports news, league schedules and standings, player profiles, and game wikis. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=sportskeeda-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-sportskeeda", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-sportskeeda/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
