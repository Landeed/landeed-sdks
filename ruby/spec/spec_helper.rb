require "landeed"
require "webmock/rspec"

WebMock.disable_net_connect!

RSpec.configure do |config|
  config.disable_monkey_patching!
end
