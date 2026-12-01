{{- .Page.Store.Set "tdOutputFormat" "markdown" -}}
# {{ .Title | strings.TrimSpace }}
{{- with .Description | strings.TrimSpace }}

> {{ replace . "\n" "\n> " }}
{{- end }}
{{- $landing := partial "landing/data.html" . -}}
{{- $sections := slice -}}
{{- range $index, $entry := $landing.sections -}}
  {{- if and (reflect.IsMap $entry) $entry.partial -}}
    {{- $section := partial "landing/entry.html" (dict "home" $landing "entry" $entry) -}}
    {{- if and $section.enabled $section.data -}}
      {{- $data := $section.data -}}
      {{- if and (not $data.title) (not $data.hide_eyebrow) $data.eyebrow -}}
        {{- $data = merge $data (dict "title" $data.eyebrow "hide_eyebrow" true) -}}
      {{- end -}}
      {{- if eq $entry.partial "landing/sections/live-metrics.html" -}}
        {{- $items := slice -}}
        {{- range $metric := partial "landing/live-metric-items.html" $data -}}
          {{- with $metric.desc -}}
            {{- $metric = merge $metric (dict "label" (printf "%s — %s" $metric.label .)) -}}
          {{- end -}}
          {{- $items = $items | append $metric -}}
        {{- end -}}
        {{- $entry = dict "type" "metrics" "data" (merge $data (dict "items" $items)) -}}
      {{- else -}}
        {{- /* Use the site's own catalog and post renderers. Detailed cards
             give each link its own paragraph in the Markdown export. */ -}}
        {{- if eq $entry.partial "landing/sections/link-cards.html" -}}
          {{- $data = merge $data (dict "detailed" true "level" 2) -}}
        {{- end -}}
        {{- $entry = merge $entry (dict "data" $data) -}}
        {{- $html := partial "landing/section.html" (dict "page" $ "home" $landing "entry" $entry "index" $index) -}}
        {{- $entry = dict "type" "markdown" "data" (dict "body" (transform.HTMLToMarkdown $html)) -}}
      {{- end -}}
    {{- end -}}
  {{- end -}}
  {{- $sections = $sections | append $entry -}}
{{- end -}}
{{- with partial "landing/text.html" (dict "page" . "data" (merge $landing (dict "sections" $sections))) | strings.TrimSpace }}

{{ . | safeHTML }}
{{- end -}}
