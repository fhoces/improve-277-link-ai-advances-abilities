# Second calculation in another language, written from the do-file and not from the Python code.
# Usage: Rscript --vanilla test/check_independent.R <folder of inputs> <folder of outputs>
suppressMessages({library(readxl); library(data.table)})
a <- commandArgs(TRUE); IN <- a[1]; OUT <- a[2]
cl <- function(x) gsub("[ -]", "", tolower(x))
s <- fread(file.path(IN, "preliminary_slopes.csv"))
m <- as.data.table(read_excel(file.path(IN, "mapping_matrix.xlsx"), "Combined"))
x <- merge(s, m[, -"ability_id"], by = "abilities"); stopifnot(nrow(x) == 16)
w <- colSums(as.matrix(x[, -(1:2)]) * x$Score); names(w) <- cl(names(w)); stopifnot(length(w) == 52)
o <- as.data.table(read_excel(file.path(IN, "onet_skills_occupations.xlsx"), "Abilities", guess_max = 2e5))
o <- dcast(o, `O*NET-SOC Code` + `Element Name` ~ `Scale Name`, value.var = "Data Value")
o[, z := Importance / 5 * Level / 7 * w[cl(`Element Name`)]]; stopifnot(!anyNA(o$z))
q <- o[, .(z = sum(z)), by = .(k = `O*NET-SOC Code`)][, .(score_r = mean(z)), by = .(occ_code = substr(k, 1, 7))]
p <- fread(file.path(OUT, "occupation_scores.csv"))
j <- merge(p, q, by = "occ_code"); stopifnot(nrow(j) == 773, nrow(q) == 773)
setorder(j, -score_r)
d <- max(abs(j$score - j$score_r)); same <- identical(j$rank, seq_len(773L))
b <- as.data.table(suppressMessages(read_excel(file.path(IN, "20181021_bls_code_changes.xlsx"), "2010_code_changes")))
g <- merge(q, b, by.x = "occ_code", by.y = "2010_OCC_CODE"); ct <- cor.test(g$score_r, as.numeric(g$`Definition Change`))
cat("largest difference between the two calculations:", d, "\nsame order of all 773 codes:", same,
    "\ncorrelation:", ct$estimate, "p:", ct$p.value, "n:", nrow(g), "\n")
if (d > 1e-9 || !same) quit(status = 1)
