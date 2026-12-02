# frozen_string_literal: true

# Structural validation, not a certification of technical recommendations.
require 'yaml'
require 'json'
require 'date'

errors = []
pages = {}
routes = {}
%w[en ru].each do |lang|
  Dir.glob("site/content/_#{lang}/**/*.md").sort.each do |path|
    source = File.read(path, encoding: 'bom|utf-8')
    match = source.match(/\A---\s*\r?\n(.*?)\r?\n---\s*(?:\r?\n|\z)/m)
    unless match
      errors << "#{path}: missing YAML front matter"
      next
    end
    begin
      meta = YAML.safe_load(match[1], permitted_classes: [Date, Time])
    rescue Psych::Exception => e
      errors << "#{path}: #{e.message}"
      next
    end
    unless meta.is_a?(Hash)
      errors << "#{path}: metadata must be a mapping"
      next
    end
    %w[title description lang translation_key permalink].each do |field|
      errors << "#{path}: missing #{field}" unless meta[field].is_a?(String) && !meta[field].strip.empty?
    end
    errors << "#{path}: wrong language" unless meta['lang'] == lang
    key = [lang, meta['translation_key']]
    errors << "#{path}: duplicate translation key #{key.join('/')}" if pages.key?(key)
    pages[key] = path
    route = meta['permalink']
    unless route.is_a?(String) && route.match?(%r{\A/[a-zA-Z0-9_./-]*\z}) && !route.include?('..') &&
           (lang == 'ru' ? route.start_with?('/ru/') : !route.start_with?('/ru/'))
      errors << "#{path}: invalid or wrong-language permalink"
      next
    end
    puts "ROUTE #{path} #{route}" if ARGV.include?('--routes')
    output = route.end_with?('/') ? route + 'index.html' : route
    errors << "#{path}: duplicate output #{output}" if routes.key?(output)
    routes[output] = path
    if ARGV.include?('--built') && !File.file?("_site#{output}")
      errors << "#{path}: missing generated page #{output}"
    end
  end
end

nav = JSON.parse(File.read('site/data/guide_nav.json'))
ids = []
nav_keys = []
nav.each do |group|
  id = group.fetch('id')
  errors << "duplicate category: #{id}" if ids.include?(id)
  ids << id
  %w[en ru].each do |lang|
    path = (lang == 'ru' ? '/ru' : '') + group.fetch('path') + 'index.html'
    errors << "missing category page #{path}" unless routes.key?(path)
  end
  group.fetch('items').each do |entry|
    key = entry.fetch('key')
    errors << "duplicate navigation entry #{key}" if nav_keys.include?(key)
    nav_keys << key
    errors << "navigation target missing: #{key}" unless pages.key?(['en', key])
    puts "English fallback: #{key}" unless pages.key?(['ru', key])
  end
end

en = pages.keys.select { |lang, _| lang == 'en' }.map(&:last)
ru = pages.keys.select { |lang, _| lang == 'ru' }.map(&:last)
puts "English source pages: #{en.size}"
puts "Russian source pages: #{ru.size}"
puts "Matched translations: #{(en & ru).size}"
puts "English-only keys: #{(en - ru).sort.join(', ')}"
puts "Russian-only keys: #{(ru - en).sort.join(', ')}"
puts "Categories: #{ids.size}; navigation entries: #{nav_keys.size}"
puts "Technical claim verification is outside this automated check."
abort errors.join("\n") unless errors.empty?
puts 'Content structure verified.'
