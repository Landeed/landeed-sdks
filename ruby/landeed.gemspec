require_relative "lib/landeed/version"

Gem::Specification.new do |s|
  s.name        = "landeed"
  s.version     = Landeed::VERSION
  s.authors     = ["Landeed"]
  s.summary     = "Ruby client for the Landeed Developer API"
  s.description = "Ruby client for the Landeed Developer API: Indian land records, encumbrance certificates " \
                  "and property documents. Generated from the API's OpenAPI schema."
  s.homepage    = "https://landeed.com"
  s.license     = "MIT"
  s.required_ruby_version = ">= 3.1"
  s.metadata = {
    "homepage_uri" => "https://landeed.com",
    "documentation_uri" => "https://web.landeed.com/developers/docs",
    "source_code_uri" => "https://github.com/Landeed/landeed-sdks/tree/main/ruby",
    "changelog_uri" => "https://github.com/Landeed/landeed-sdks/releases",
    "bug_tracker_uri" => "https://github.com/Landeed/landeed-sdks/issues",
    "rubygems_mfa_required" => "true",
  }

  s.files         = Dir["lib/**/*.rb"].sort + %w[LICENSE README.md]
  s.require_paths = ["lib"]

  s.add_dependency "faraday", ">= 1.0.1", "< 3.0"
  s.add_dependency "faraday-multipart"
  s.add_dependency "logger"
  s.add_dependency "marcel"
end
