# frozen_string_literal: true

# Structural validation, not a certification of technical recommendations.
require 'yaml'
require 'json'
require 'date'

errors = []
pages = {}
routes = {}
aliases = {}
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
    slug = path.delete_prefix("site/content/_#{lang}/").delete_suffix('.md').sub(%r{(^|/)index\z}, '')
    expected_route = (lang == 'ru' ? '/ru' : '') + '/' + (slug.empty? ? '' : slug + '/')
    errors << "#{path}: permalink must match source path (#{expected_route})" unless route == expected_route
    Array(meta['redirect_from']).each do |old|
      unless old.is_a?(String) && old.start_with?('/') && !old.include?('..')
        errors << "#{path}: invalid redirect alias"
        next
      end
      errors << "#{path}: duplicate redirect alias #{old}" if aliases.key?(old)
      aliases[old] = route
    end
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

legacy = JSON.parse(File.read('scripts/legacy-routes.json'))
legacy.each do |old, canonical|
  errors << "legacy redirect missing or changed: #{old} -> #{canonical}" unless aliases[old] == canonical
end
aliases.each do |old, canonical|
  output = old.end_with?('/') ? old + 'index.html' : old
  errors << "redirect shadows canonical route: #{old}" if routes.key?(output)
  next unless ARGV.include?('--built')
  file = "_site#{output}"
  expected = "https://h4zvenn.github.io/trionix-gaming#{canonical}"
  if !File.file?(file)
    errors << "missing generated redirect: #{old}"
  else
    html = File.read(file, encoding: 'utf-8')
    errors << "wrong redirect target: #{old} -> #{canonical}" unless html.include?(expected)
  end
end
if ARGV.include?('--built')
  css_path = '_site/assets/css/style.css'
  if File.file?(css_path)
    css = File.read(css_path, encoding: 'utf-8')
    %w[.site-header .doc-content .guide-library .library-category .game-directory].each do |selector|
      errors << "compiled CSS missing #{selector}" unless css.include?(selector)
    end
  else
    errors << "missing compiled stylesheet #{css_path}"
  end
  %w[en ru].each do |lang|
    prefix = lang == 'ru' ? '/ru' : ''
    root = "_site#{prefix}/docs/index.html"
    if File.file?(root)
      html = File.read(root, encoding: 'utf-8')
      links = html.scan(/<a class="library-category" href="([^"]+)"/).flatten
      expected = nav.map { |group| "/trionix-gaming#{prefix}#{group.fetch('path')}" }
      errors << "#{root}: category links missing or duplicated" unless links.sort == expected.sort
    end
    nav.each do |group|
      category = "_site#{prefix}#{group.fetch('path')}index.html"
      next unless File.file?(category)
      html = File.read(category, encoding: 'utf-8')
      marker = group.fetch('id') == 'games' ? 'class="game-directory"' : 'class="guide-list"'
      errors << "#{category}: missing rendered category content" unless html.include?(marker)
      errors << "#{category}: rendered HTML was escaped" if html.include?('&lt;section class="guide-catalog-group"')
    end
  end
  routes.each do |output, path|
    next unless File.file?("_site#{output}")
    html = File.read("_site#{output}", encoding: 'utf-8')
    errors << "#{path}: missing stylesheet reference" unless html.include?('href="/trionix-gaming/assets/css/style.css"')
    errors << "#{path}: removed sidebar or search is present" if html.match?(/class="[^"]*\b(?:doc-nav|guide-menu|guide-search)\b/) || html.include?('id="guide-filter"')
    errors << "#{path}: removed article outline is present" if html.match?(/class="[^"]*\b(?:article-toc|on-this-page)\b/)
    related = html[/<nav class="related-guides"[^>]*>(.*?)<\/nav>/m, 1]
    if related
      links = related.scan(/<a\b[^>]*\bhref="([^"]+)"/).flatten
      errors << "#{path}: duplicate related guide" unless links.uniq == links
      canonical = "/trionix-gaming#{output.delete_suffix('index.html')}"
      errors << "#{path}: related guide links to itself" if links.include?(canonical)
    end
  end
end

puts "Registered migrated routes: #{legacy.size}; all redirect aliases: #{aliases.size}"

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
