# =============================================================================
# analyze_amr.R  -  Optional R version of the same mini-project (base R only)
# =============================================================================
# Same analysis as analyze_amr.py, written with base R (no extra packages needed).
#
# Run it from this folder:
#   - In RStudio: open this file and click "Source"
#   - In a terminal (Command Prompt / PowerShell):   Rscript analyze_amr.R
#
# Outputs go to output/ with an "R_" prefix so they don't overwrite the Python charts.
# =============================================================================

# --- 1. Find this script's folder so it works no matter where you start it ----
args <- commandArgs(trailingOnly = FALSE)
file_arg <- grep("^--file=", args, value = TRUE)
if (length(file_arg) > 0) {
  here <- dirname(normalizePath(sub("^--file=", "", file_arg[1])))
} else if (requireNamespace("rstudioapi", quietly = TRUE) && rstudioapi::isAvailable()) {
  here <- dirname(rstudioapi::getActiveDocumentContext()$path)
} else {
  here <- getwd()
}
data_file <- file.path(here, "data", "ecoli_amr_mic.csv")
out_dir <- file.path(here, "output")
dir.create(out_dir, showWarnings = FALSE)

# --- 2. Settings -------------------------------------------------------------
mic_antibiotics <- c("ciprofloxacin", "tetracycline", "ampicillin", "meropenem")

# Antibiotic -> antimicrobial category (Magiorakos et al. 2012).
# MDR = resistant (R) to at least one agent in 3 or more categories.
category <- c(
  "ampicillin" = "Penicillins",
  "ampicillin/sulbactam" = "Penicillins + beta-lactamase inhibitor",
  "cefotaxime" = "Extended-spectrum cephalosporins",
  "ceftazidime" = "Extended-spectrum cephalosporins",
  "ceftazidime/avibactam" = "Extended-spectrum cephalosporins",
  "ertapenem" = "Carbapenems",
  "meropenem" = "Carbapenems",
  "amikacin" = "Aminoglycosides",
  "streptomycin" = "Aminoglycosides",
  "ciprofloxacin" = "Fluoroquinolones",
  "nalidixic acid" = "Fluoroquinolones",
  "sulfamethoxazole/trimethoprim" = "Folate pathway inhibitors",
  "tetracycline" = "Tetracyclines",
  "tigecycline" = "Glycylcyclines",
  "chloramphenicol" = "Phenicols",
  "colistin" = "Polymyxins",
  "azithromycin" = "Macrolides"
)

col_s <- "#4C9A6A"; col_i <- "#E8B84B"; col_r <- "#C8473D"; col_grey <- "#7C8B99"
source_note <- paste("Data: 61 E. coli isolates, rabbit farms, Sichuan, China",
                     "(Hu et al. 2025, doi:10.3389/fcimb.2025.1663852), via BV-BRC. CLSI M100.")

pretty <- function(x) paste0(toupper(substring(x, 1, 1)), substring(x, 2))

# MIC text like "<=0.25", ">32", "8/152" -> numeric value (first number only)
mic_value <- function(x) as.numeric(sub("^(<=|>=|<|>)?\\s*([0-9.]+).*$", "\\2", x))
mic_sign <- function(x) ifelse(grepl("^(<=|>=|<|>)", x), sub("^(<=|>=|<|>).*$", "\\1", x), "")

# --- 3. Load data ------------------------------------------------------------
df <- read.csv(data_file, stringsAsFactors = FALSE, colClasses = "character")
df$category <- unname(category[df$antibiotic])
df$category[is.na(df$category)] <- "Other"
n_isolates <- length(unique(df$isolate))

cat(strrep("=", 64), "\n")
cat("E. coli antibiotic resistance mini-project (R)\n")
cat(strrep("=", 64), "\n")
cat("Rows (isolate x antibiotic tests):", nrow(df), "\n")
cat("Isolates:", n_isolates, "   Antibiotics:", length(unique(df$antibiotic)), "\n\n")
cat("Overall interpretation counts:\n")
print(table(factor(df$interpretation, levels = c("S", "I", "R"))))

# --- 4. Resistance by antibiotic --------------------------------------------
tab <- as.data.frame.matrix(table(df$antibiotic, factor(df$interpretation, levels = c("S", "I", "R"))))
tab$antibiotic <- rownames(tab)
tab$n_tested <- tab$S + tab$I + tab$R
tab$percent_R <- round(100 * tab$R / tab$n_tested, 1)
tab$percent_I <- round(100 * tab$I / tab$n_tested, 1)
tab$percent_S <- round(100 * tab$S / tab$n_tested, 1)
tab <- tab[order(-tab$percent_R, -tab$percent_I), c("antibiotic", "n_tested", "S", "I", "R",
                                                     "percent_S", "percent_I", "percent_R")]
rownames(tab) <- NULL
cat("\nResistance by antibiotic (sorted by % resistant):\n")
print(tab[, c("antibiotic", "n_tested", "S", "I", "R", "percent_R")], row.names = FALSE)
write.csv(tab, file.path(out_dir, "R_summary_resistance_by_antibiotic.csv"), row.names = FALSE)

# --- 5. Multidrug resistance per isolate ------------------------------------
isolates <- sort(unique(df$isolate))
mdr <- data.frame(
  isolate = isolates,
  antibiotics_tested = sapply(isolates, function(i) length(unique(df$antibiotic[df$isolate == i]))),
  antibiotics_R = sapply(isolates, function(i) sum(df$isolate == i & df$interpretation == "R")),
  categories_R = sapply(isolates, function(i) length(unique(df$category[df$isolate == i & df$interpretation == "R"]))),
  row.names = NULL
)
mdr$MDR <- mdr$categories_R >= 3
mdr <- mdr[order(-mdr$categories_R, -mdr$antibiotics_R), ]
n_mdr <- sum(mdr$MDR)
cat(sprintf("\nMDR isolates (R to >= 3 antibiotic categories): %d of %d (%.1f%%)\n",
            n_mdr, n_isolates, 100 * n_mdr / n_isolates))
print(table(mdr$categories_R))
write.csv(mdr, file.path(out_dir, "R_summary_mdr_by_isolate.csv"), row.names = FALSE)

# --- 6. Figure 1: stacked S/I/R bars by antibiotic --------------------------
png(file.path(out_dir, "R_fig1_resistance_by_antibiotic.png"), width = 2700, height = 2100, res = 300)
par(mar = c(6.5, 15, 4.5, 4), family = "sans", col.axis = "#22303C", col.lab = "#22303C")
t1 <- tab[nrow(tab):1, ]  # highest resistance on top
m <- t(as.matrix(t1[, c("percent_S", "percent_I", "percent_R")]))
bp <- barplot(m, horiz = TRUE, col = c(col_s, col_i, col_r), border = "white",
              names.arg = pretty(t1$antibiotic), las = 1, xlim = c(0, 112), xaxt = "n",
              space = 0.4, cex.names = 0.85)
axis(1, at = seq(0, 100, 20), col = "#8A96A0")
abline(v = seq(0, 100, 20), col = "#E3E8EC")
bp <- barplot(m, horiz = TRUE, col = c(col_s, col_i, col_r), border = "white",
              names.arg = pretty(t1$antibiotic), las = 1, xlim = c(0, 112), xaxt = "n",
              space = 0.4, cex.names = 0.85, add = TRUE)
text(103, bp, sprintf("%.0f%% R", t1$percent_R), adj = 0, cex = 0.8,
     col = ifelse(t1$percent_R > 0, col_r, "#6B7780"),
     font = ifelse(t1$percent_R >= 50, 2, 1), xpd = NA)
mtext("Antibiotic susceptibility of E. coli isolates", side = 3, line = 2.4, adj = 0, font = 2, cex = 1.15)
mtext(sprintf("%d isolates tested against %d antibiotics", n_isolates, nrow(tab)),
      side = 3, line = 0.8, adj = 0, cex = 0.85, col = "#5B6872")
mtext("Share of isolates (%)", side = 1, line = 2.6)
legend("bottom", inset = c(0, -0.2), horiz = TRUE, bty = "n", xpd = NA,
       legend = c("Susceptible (S)", "Intermediate (I)", "Resistant (R)"),
       fill = c(col_s, col_i, col_r), border = NA)
mtext(source_note, side = 1, line = 5.2, adj = 0, cex = 0.6, col = "#6B7780")
dev.off()

# --- 7. Figure 2: MIC distributions -----------------------------------------
png(file.path(out_dir, "R_fig2_mic_distribution.png"), width = 3960, height = 1440, res = 300)
par(mfrow = c(1, length(mic_antibiotics)), family = "sans", oma = c(4.5, 1, 3.2, 0))
ymax <- 0
for (ab in mic_antibiotics) {
  sub <- df[df$antibiotic == ab, ]
  ymax <- max(ymax, max(table(mic_value(sub$mic_mg_L))))
}
for (ab in mic_antibiotics) {
  par(mar = c(5, 4.2, 2.5, 1))
  sub <- df[df$antibiotic == ab, ]
  sub$v <- mic_value(sub$mic_mg_L)
  levs <- sort(unique(sub$v))
  m <- sapply(levs, function(v) c(S = sum(sub$v == v & sub$interpretation == "S"),
                                  I = sum(sub$v == v & sub$interpretation == "I"),
                                  R = sum(sub$v == v & sub$interpretation == "R")))
  # axis labels: original MIC text (keeps "<=" and ">"), without the 2nd drug of combinations
  mic_texts <- unique(sub("/.*$", "", sub$mic_mg_L))
  mic_nums <- suppressWarnings(as.numeric(gsub("[<>= ]", "", mic_texts)))
  labels <- mic_texts[match(levs, mic_nums)]
  bp <- barplot(m, col = c(col_s, col_i, col_r), border = "white", names.arg = labels,
                las = 2, ylim = c(0, ymax + 6), cex.names = 0.95, space = 0.35,
                col.axis = "#22303C")
  text(bp, colSums(m) + 1.8, colSums(m), cex = 0.75, col = "#5B6872")
  cens <- sort(unique(sub$mic_mg_L[mic_sign(sub$mic_mg_L) != ""]))
  note <- if (length(cens)) paste("Censored values:", paste(cens, collapse = ", ")) else "All MICs exact"
  title(main = pretty(ab), cex.main = 1.05)
  mtext(paste0("MIC (mg/L)\n", note), side = 1, line = 3.6, cex = 0.7)
  if (ab == mic_antibiotics[1]) mtext("Number of isolates", side = 2, line = 2.6, cex = 0.85)
}
mtext("MIC distributions: where isolates sit on the concentration scale",
      side = 3, outer = TRUE, adj = 0.01, font = 2, cex = 1.1)
par(fig = c(0, 1, 0, 1), oma = c(0, 0, 0, 0), mar = c(0, 0, 0, 0), new = TRUE)
plot(0, 0, type = "n", bty = "n", xaxt = "n", yaxt = "n", xlab = "", ylab = "")
legend("bottom", horiz = TRUE, bty = "n", inset = 0.045,
       legend = c("Susceptible (S)", "Intermediate (I)", "Resistant (R)"),
       fill = c(col_s, col_i, col_r), border = NA)
text(0, -1.25, source_note, adj = 0, cex = 0.6, col = "#6B7780", xpd = NA)
dev.off()

# --- 8. Figure 3: multidrug resistance --------------------------------------
png(file.path(out_dir, "R_fig3_multidrug_resistance.png"), width = 2550, height = 1560, res = 300)
par(mar = c(5.5, 4.5, 4.5, 1), family = "sans", col.axis = "#22303C", col.lab = "#22303C")
dist <- table(factor(mdr$categories_R, levels = 0:max(mdr$categories_R)))
cols <- ifelse(as.numeric(names(dist)) >= 3, col_r, col_grey)
bp <- barplot(dist, col = cols, border = NA, ylim = c(0, max(dist) + 3.5),
              xlab = "", ylab = "Number of isolates", names.arg = names(dist), col.axis = "#22303C")
abline(h = pretty(c(0, max(dist) + 3)), col = "#E3E8EC")
bp <- barplot(dist, col = cols, border = NA, ylim = c(0, max(dist) + 3.5),
              names.arg = names(dist), add = TRUE, axes = FALSE)
text(bp, dist + 0.5, ifelse(dist > 0, dist, ""), font = 2, cex = 0.9)
abline(v = (bp[3] + bp[4]) / 2, col = col_r, lty = 2)
text(bp[1] - 0.4, max(dist) + 2.6, "Dashed line: MDR threshold\n(resistant to 3 or more categories)",
     col = col_r, adj = 0, cex = 0.8)
mtext("Number of antibiotic categories the isolate is resistant to", side = 1, line = 2.6)
mtext("Multidrug resistance (MDR) among E. coli isolates", side = 3, line = 2.4, adj = 0, font = 2, cex = 1.15)
mtext(sprintf("%d of %d isolates (%.0f%%) are multidrug-resistant", n_mdr, n_isolates, 100 * n_mdr / n_isolates),
      side = 3, line = 0.8, adj = 0, cex = 0.9, col = "#5B6872")
legend("topright", bty = "n", legend = c("Not MDR (0-2 categories)", "MDR (3 or more categories)"),
       fill = c(col_grey, col_r), border = NA, cex = 0.85)
mtext(paste0(source_note, "\nMDR = resistant to at least one agent in 3 or more antimicrobial categories (Magiorakos et al. 2012)."),
      side = 1, line = 4.2, adj = 0, cex = 0.6, col = "#6B7780")
dev.off()

cat("\nSaved tables and charts in:", out_dir, "\n")
cat("  - R_fig1_resistance_by_antibiotic.png\n  - R_fig2_mic_distribution.png\n  - R_fig3_multidrug_resistance.png\n")
cat("Done.\n")
