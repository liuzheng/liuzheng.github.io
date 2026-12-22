# Replaces {{version}} placeholders in third_party_libraries URLs.
# Local replacement for the jekyll-3rd-party-libraries gem, which pulls in
# the vulnerable css_parser dependency even though we do not download assets.
Jekyll::Hooks.register :site, :after_init do |site|
  libraries = site.config['third_party_libraries']
  next unless libraries.is_a?(Hash)

  libraries.each do |key, value|
    next if key == 'download'
    next unless value.is_a?(Hash) && value['url'].is_a?(Hash)

    value['url'].each do |type, url|
      if url.is_a?(Hash)
        url.each do |type2, url2|
          next unless url2.is_a?(String) && url2.include?('{{version}}')
          value['url'][type][type2] = url2.gsub('{{version}}', value['version'].to_s)
        end
      elsif url.is_a?(String) && url.include?('{{version}}')
        value['url'][type] = url.gsub('{{version}}', value['version'].to_s)
      end
    end
  end
end
