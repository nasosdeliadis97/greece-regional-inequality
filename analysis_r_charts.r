options(repos = c(CRAN = "https://cloud.r-project.org"))

# =====================================================
# Greece Regional Inequality
# Visualizations
# =====================================================

packages <- c(
  "readr",
  "dplyr",
  "ggplot2",
  "scales",
  "ggrepel",
  "forcats",
  "stringr",
  "tidyr",
  "viridis"
)

missing_packages <- packages[!packages %in% rownames(installed.packages())]

if (length(missing_packages) > 0) {
  install.packages(missing_packages)
}

invisible(lapply(packages, library, character.only = TRUE))

# =====================================================
# Load data
# =====================================================

df <- read_csv("greece_regional_unemployment.csv", show_col_types = FALSE)
change_df <- read_csv("regional_unemployment_change.csv", show_col_types = FALSE)
gap_df <- read_csv("yearly_regional_gap.csv", show_col_types = FALSE)
summary_df <- read_csv("regional_summary.csv", show_col_types = FALSE)

dir.create("charts", showWarnings = FALSE)

latest_year <- max(df$year)
first_year <- min(df$year)

# =====================================================
# Theme
# =====================================================

theme_portfolio <- function() {
  theme_minimal(base_family = "Helvetica", base_size = 13) +
    theme(
      plot.title = element_text(face = "bold", size = 18, color = "#172033"),
      plot.subtitle = element_text(size = 11, color = "#4b5563", margin = margin(b = 14)),
      plot.caption = element_text(size = 9, color = "#6b7280", hjust = 0),
      axis.title = element_text(size = 11, color = "#374151"),
      axis.text = element_text(size = 10, color = "#374151"),
      panel.grid.minor = element_blank(),
      panel.grid.major.y = element_blank(),
      plot.background = element_rect(fill = "white", color = NA),
      panel.background = element_rect(fill = "white", color = NA),
      legend.position = "bottom",
      legend.title = element_text(size = 10),
      legend.text = element_text(size = 9)
    )
}

save_chart <- function(plot, filename, width = 11, height = 7) {
  ggsave(
    filename = paste0("charts/", filename),
    plot = plot,
    width = width,
    height = height,
    dpi = 320,
    bg = "white"
  )
}

source_caption <- "Source: Eurostat regional statistics, tgs00010"

# =====================================================
# 1. Latest regional ranking
# =====================================================

latest_df <- df %>%
  filter(year == latest_year) %>%
  arrange(unemployment_rate) %>%
  mutate(region = fct_reorder(geo_label, unemployment_rate))

p1 <- ggplot(latest_df, aes(x = unemployment_rate, y = region)) +
  geom_col(width = 0.72, fill = "#2563eb") +
  geom_text(
    aes(label = paste0(round(unemployment_rate, 1), "%")),
    hjust = -0.15,
    size = 3.6,
    color = "#172033"
  ) +
  scale_x_continuous(
    labels = label_percent(scale = 1),
    expand = expansion(mult = c(0, 0.14))
  ) +
  labs(
    title = paste0("Regional Unemployment Ranking in Greece, ", latest_year),
    subtitle = "Unemployment rate by Greek NUTS 2 region.",
    x = "Unemployment rate",
    y = NULL,
    caption = source_caption
  ) +
  theme_portfolio()

save_chart(p1, "r_latest_regional_unemployment_ranking.png")

# =====================================================
# 2. Regional unemployment trends
# =====================================================

small_trend_df <- df %>%
  mutate(
    region_label = str_wrap(geo_label, width = 18)
  )

latest_labels <- small_trend_df %>%
  filter(year == latest_year) %>%
  mutate(
    label_year = year + 0.35,
    value_label = paste0(round(unemployment_rate, 1), "%")
  )

p2 <- ggplot(small_trend_df, aes(x = year, y = unemployment_rate, group = geo_label)) +
  geom_line(color = "#2563eb", linewidth = 1.05) +
  geom_point(color = "#2563eb", size = 1.8) +
  geom_text(
    data = latest_labels,
    aes(x = label_year, y = unemployment_rate, label = value_label),
    inherit.aes = FALSE,
    hjust = 0,
    size = 3,
    color = "#172033"
  ) +
  facet_wrap(~ region_label, ncol = 4) +
  scale_y_continuous(
    labels = label_percent(scale = 1),
    limits = c(0, max(df$unemployment_rate, na.rm = TRUE) + 4)
  ) +
  scale_x_continuous(
    breaks = c(first_year, 2018, 2021, latest_year),
    limits = c(first_year, latest_year + 1)
  ) +
  labs(
    title = "Regional Unemployment Trends in Greece",
    subtitle = "Each panel shows the unemployment trajectory of one Greek NUTS 2 region.",
    x = NULL,
    y = "Unemployment rate",
    caption = source_caption
  ) +
  theme_portfolio() +
  theme(
    legend.position = "none",
    strip.text = element_text(face = "bold", size = 10, color = "#172033"),
    panel.grid.major.y = element_line(color = "#e5e7eb"),
    panel.grid.major.x = element_line(color = "#f1f5f9"),
    axis.text.x = element_text(size = 8),
    plot.margin = margin(10, 35, 10, 10)
  ) +
  coord_cartesian(clip = "off")

save_chart(p2, "r_regional_unemployment_trends.png", width = 14, height = 9)

# =====================================================
# 3. Regional unemployment gap over time
# =====================================================

gap_labels <- gap_df %>%
  mutate(
    label_type = case_when(
      year == first_year ~ "First year",
      regional_gap == max(regional_gap, na.rm = TRUE) ~ "Highest gap",
      regional_gap == min(regional_gap, na.rm = TRUE) ~ "Lowest gap",
      year == latest_year ~ "Latest year",
      TRUE ~ NA_character_
    ),
    label = paste0(label_type, "\n", year, ": ", round(regional_gap, 1), " pp")
  ) %>%
  filter(!is.na(label_type)) %>%
  distinct(year, .keep_all = TRUE)

p3 <- ggplot(gap_df, aes(x = year, y = regional_gap)) +
  geom_line(color = "#1d4ed8", linewidth = 1.35) +
  geom_point(color = "#1d4ed8", size = 2.8) +
  geom_point(
    data = gap_labels,
    aes(x = year, y = regional_gap),
    color = "#172033",
    size = 3.6
  ) +
  ggrepel::geom_text_repel(
    data = gap_labels,
    aes(label = label),
    size = 3.4,
    color = "#172033",
    lineheight = 0.95,
    box.padding = 0.45,
    point.padding = 0.35,
    segment.color = "#94a3b8",
    segment.linewidth = 0.35,
    min.segment.length = 0,
    max.overlaps = Inf
  ) +
  scale_y_continuous(
    labels = function(x) paste0(x, " pp"),
    limits = c(0, max(gap_df$regional_gap, na.rm = TRUE) + 4),
    expand = expansion(mult = c(0, 0.06))
  ) +
  scale_x_continuous(
    breaks = sort(unique(gap_df$year)),
    expand = expansion(mult = c(0.04, 0.08))
  ) +
  labs(
    title = "Regional Unemployment Gap Over Time",
    subtitle = "Difference between the highest and lowest regional unemployment rate each year.",
    x = NULL,
    y = "Regional gap",
    caption = source_caption
  ) +
  theme_portfolio() +
  theme(
    panel.grid.major.y = element_line(color = "#e5e7eb"),
    panel.grid.major.x = element_line(color = "#f1f5f9"),
    axis.text.x = element_text(angle = 45, hjust = 1),
    plot.margin = margin(16, 34, 16, 24)
  )

save_chart(p3, "r_regional_unemployment_gap.png", width = 11.5, height = 7)

# =====================================================
# 4. Regional unemployment heatmap
# =====================================================

region_order <- summary_df %>%
  arrange(desc(average_unemployment)) %>%
  pull(geo_label)

heatmap_df <- df %>%
  mutate(
    geo_label = factor(geo_label, levels = region_order)
  )

p4 <- ggplot(heatmap_df, aes(x = factor(year), y = geo_label, fill = unemployment_rate)) +
  geom_tile(color = "white", linewidth = 0.45) +
  scale_fill_viridis_c(
    option = "C",
    labels = label_percent(scale = 1)
  ) +
  labs(
    title = "Regional Unemployment Heatmap",
    subtitle = "Darker cells indicate higher unemployment rates by region and year.",
    x = NULL,
    y = NULL,
    fill = "Unemployment",
    caption = source_caption
  ) +
  theme_portfolio() +
  theme(
    panel.grid = element_blank(),
    axis.text.x = element_text(angle = 45, hjust = 1)
  )

save_chart(p4, "r_regional_unemployment_heatmap.png", width = 12, height = 7)

# =====================================================
# 5. Change from first year to latest year
# =====================================================

change_plot_df <- change_df %>%
  mutate(
    region = fct_reorder(geo_label, change_pp),
    direction = if_else(change_pp <= 0, "Decrease", "Increase")
  )

p5 <- ggplot(change_plot_df, aes(x = change_pp, y = region, fill = direction)) +
  geom_col(width = 0.72) +
  geom_vline(xintercept = 0, linewidth = 0.7, color = "#111827") +
  geom_text(
    aes(label = paste0(round(change_pp, 1), " pp")),
    hjust = if_else(change_plot_df$change_pp <= 0, 1.15, -0.15),
    size = 3.5,
    color = "#172033"
  ) +
  scale_fill_manual(values = c("Decrease" = "#16a34a", "Increase" = "#dc2626")) +
  scale_x_continuous(labels = function(x) paste0(x, " pp")) +
  labs(
    title = paste0("Change in Regional Unemployment, ", first_year, "–", latest_year),
    subtitle = "Percentage point change in unemployment rate by Greek region.",
    x = "Change in percentage points",
    y = NULL,
    fill = NULL,
    caption = source_caption
  ) +
  theme_portfolio()

save_chart(p5, "r_regional_unemployment_change.png")

# =====================================================
# Done
# =====================================================

print("R charts created successfully:")
print(list.files("charts"))