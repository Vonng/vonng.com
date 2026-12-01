{{- .Page.Store.Set "tdOutputFormat" "markdown" -}}
# {{ .Title | strings.TrimSpace }}
{{- with .Description | strings.TrimSpace }}

> {{ replace . "\n" "\n> " }}
{{- end }}
{{- $landing := partial "landing/data.html" . -}}
{{- range $index, $entry := $landing.sections -}}
  {{- $text := "" -}}
  {{- if and (reflect.IsMap $entry) $entry.partial -}}
    {{- /* Site partials resolve shared catalogs, live metrics and recent posts. */ -}}
    {{- $text = partial "landing/section.html" (dict "page" $ "home" $landing "entry" $entry "index" $index) | transform.HTMLToMarkdown -}}
  {{- else -}}
    {{- $section := merge $landing (dict "sections" (slice $entry)) -}}
    {{- $text = partial "landing/text.html" (dict "page" $ "data" $section) -}}
  {{- end -}}
  {{- with $text | strings.TrimSpace }}

{{ . | safeHTML }}
  {{- end -}}
{{- end -}}
