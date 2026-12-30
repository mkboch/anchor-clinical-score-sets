# REVISION R1 — post hoc analysis of archived outputs (Phase A/B)

## D. Citation check for the three references added for R2.1 (2026-12-28)

Each record was retrieved from the Crossref REST API (`https://api.crossref.org/works/<DOI>`) on 2026-12-28 and compared
field by field with the bibliography entry added to `paper_revision_r1/manuscript/ms_r1.tex`. Only the DOI was sent.

| key | DOI | title (Crossref) | authors (Crossref) | venue (Crossref) | volume(issue):pages | year used | check |
|---|---|---|---|---|---|---|---|
| imielinski1984 | 10.1145/1634.1886 | Incomplete Information in Relational Databases | Tomasz Imieliński; Witold Lipski | Journal of the ACM | 31(4):761-791 | 1984 (issued 1984-09-20) | match |
| arenas1999 | 10.1145/303976.303983 | Consistent query answers in inconsistent databases | Marcelo Arenas; Leopoldo Bertossi; Jan Chomicki | Proceedings of the eighteenth ACM SIGMOD-SIGACT-SIGART symposium on Principles of database systems (SIGMOD/PODS99, Philadelphia) | pages 68-79 | 1999 (issued 1999-05) | match |
| dalvi2007 | 10.1007/s00778-006-0004-3 | Efficient query evaluation on probabilistic databases | Nilesh Dalvi; Dan Suciu | The VLDB Journal | 16(4):523-544 | 2007 (print 2007-08-13; online 2006-06-10) | match; print year used, as in the reviewer's request |

What this check shows: the bibliographic details are correct. What it does not show: the characterisation of each
work in the new Related Work paragraph rests on the authors' reading of these papers (abstracts and standard
descriptions); the full texts were not re-read for this revision. AUTHOR TO CONFIRM the one-sentence summaries.
