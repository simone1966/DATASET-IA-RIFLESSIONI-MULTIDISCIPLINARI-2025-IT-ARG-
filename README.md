# Dataset: Intelligenza Artificiale: Riflessioni Multidisciplinari (Italia–Argentina, 2025)

**Riferimento Istituzionale:** Relazione Finale Prot. n. 0157545 del 19/11/2025 [UOR: DIP-108 Classif. III/14] – Dipartimento di Scienze Politiche e Giuridiche (SCIPOG), Università degli Studi di Messina (U.Op. Ricerca SPG) & Centro Culturale Italiano (CCI), Olivos, Buenos Aires (Argentina).
**Ideazione, Responsabilità di Progetto e Direzione Scientifica:** Dott. Simone Gabriele Paratore
**Gestione Operativa:** Dott. Sergio Restuccia
**Licenza:** Creative Commons Attribution 4.0 International (CC-BY-4.0)

## Struttura del Pacchetto Dati (`zenodo_dataset`)

1. `data/00_survey_instrument_T0_structure.csv`: Struttura e scala Likert del questionario core di ingresso (`FORM ddei T0`).
2. `data/01_T0_baseline_students_survey844266_N28.csv`: Distribuzioni e conteggi della rilevazione preliminare T0 sugli studenti partecipanti (LimeSurvey ID 844266, N=28).
3. `data/02_T0_second_expansion_ring_civil_survey958973_N37.csv`: Distribuzioni e conteggi del "Secondo Anello di Espansione" sulla comunità civile di Buenos Aires (LimeSurvey ID 958973, N=37).
4. `data/02b_T0_second_expansion_ring_demographics_N37.csv`: Microdati anonimizzati su età e cluster occupazionale dei 37 rispondenti della comunità civile (Indagine 958973).
5. `data/03_T1_midterm_cognitive_assessments_6labs.csv`: Risultati analitici item-by-item dei test intermedi T1 somministrati al termine dei 6 laboratori tematici (Diritto d'autore, Disuguaglianze e Bias, NLP e Linguistica, Ingegneria IA, Diritto e AI Act, Smart Contract).
6. `data/04_qualitative_reflections_corpus_N60.csv`: Corpus testuale pseudonimizzato (GDPR-compliant) delle 60 riflessioni aperte prodotte dagli studenti dopo i laboratori (ID `STU_ARG_01`–`STU_ARG_28`), arricchito con conteggio parole e caratteri.
7. `data/05_T2_final_outcome_students_survey958927_N27.csv`: Distribuzioni e conteggi del questionario finale di valutazione dell'impatto e soddisfazione T2 (LimeSurvey ID 958927, N=27).
8. `metadata/.zenodo.json`: File di metadati standard pronto per l'importazione automatica su Zenodo e l'integrazione con GitHub.

## Note Metodologiche e Conformità Etica (GDPR / FAIR)
- Tutti i nomi e cognomi degli studenti presenti nei file sorgente delle riflessioni e dei quiz T1 sono stati sostituiti con identificativi univoci pseudonimizzati (`STU_ARG_XX`) per consentire l'analisi longitudinale inter-modulo nel pieno rispetto del Regolamento (UE) 2016/679 (GDPR) e dei principi FAIR (Findable, Accessible, Interoperable, Reusable).
- Nota di verifica sui dati sorgente: nella *Relazione Finale* (p. 50) erano stati riportati per refuso tipografico alcuni conteggi di A1/A9 della comunità civile leggermente scostati rispetto al tabulato grezzo LimeSurvey (`Indagine 958973`); il file `02_T0_second_expansion_ring_civil_survey958973_N37.csv` conserva i valori esatti certificati dall'esportazione LimeSurvey (es. A1: Nessuna conoscenza=3 [8.11%], Limitata=14 [37.84%], Moderata=19 [51.35%], Approfondita=1 [2.70%]).

9. `Dataset_Completo_IA_Riflessioni_Multidisciplinari_ARG_2025.xlsx`: Cartella di lavoro Excel strutturata e formattata contenente tutti i 7 fogli dati per consultazione immediata.
10. `analysis_pipeline_ARG2025.py`: Script Python riproducibile per la validazione automatica dell'integrità dei campioni (N=28, N=37, N=60, N=27) e il calcolo delle statistiche descrittive.
11. `CITATION.cff`: File standard di citazione accademica per Zenodo e GitHub.
12. `zenodo_metadata.json`: Metadati strutturati DataCite/Zenodo.
