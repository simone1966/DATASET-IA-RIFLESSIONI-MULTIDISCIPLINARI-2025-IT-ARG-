#!/usr/bin/env python3
"""
Reproducible Data Validation & Descriptive Statistics Pipeline
Project: Intelligenza Artificiale: Riflessioni Multidisciplinari (Italia-Argentina, 2025)
Protocol: UniME Prot. n. 0157545 (19/11/2025)
Author: Simone Gabriele Paratore (U.Op. Ricerca SPG - SCIPOG, Università degli Studi di Messina)
License: CC-BY-4.0
"""

import pandas as pd

def run_validation():
    df_t0_stu = pd.read_csv("01_T0_baseline_students_survey844266_N28.csv")
    df_t0_civ = pd.read_csv("02_T0_second_expansion_ring_civil_survey958973_N37.csv")
    df_demog = pd.read_csv("02b_T0_second_expansion_ring_demographics_N37.csv")
    df_t1 = pd.read_csv("03_T1_midterm_cognitive_assessments_6labs.csv")
    df_rif = pd.read_csv("04_qualitative_reflections_corpus_N60.csv")
    df_t2 = pd.read_csv("05_T2_final_outcome_students_survey958927_N27.csv")

    print("=== 1. SAMPLE INTEGRITY CHECK ===")
    print(f"T0 Students (Survey 844266): N = {df_t0_stu['total_n'].max()}")
    print(f"T0 Civil Community (Survey 958973): N = {df_t0_civ['total_n'].max()}")
    print(f"T0 Civil Demographics: Mean Age = {df_demog['age'].mean():.2f}, SD = {df_demog['age'].std():.2f}, Median = {df_demog['age'].median():.1f}")
    print(f"T1 Midterm Labs: {df_t1['laboratory_id'].nunique()} modules, {len(df_t1)} items")
    print(f"Qualitative Corpus: {len(df_rif)} reflections from {df_rif['respondent_id'].nunique()} unique pseudonymized students")
    print(f"T2 Final Outcome (Survey 958927): N = {df_t2['total_n'].max()}")

    print("\n=== 2. T1 MEAN ACCURACY BY LABORATORY ===")
    lab_summary = df_t1.groupby(['laboratory_id', 'laboratory_title', 'respondents_n', 'mean_score_out_of_4'])['correct_percentage'].mean().reset_index()
    print(lab_summary.to_string(index=False))

    print("\n=== 3. QUALITATIVE CORPUS METRICS BY MODULE ===")
    rif_summary = df_rif.groupby('laboratory_module').agg(
        n_reflections=('reflection_id', 'count'),
        unique_students=('respondent_id', 'nunique'),
        mean_words=('word_count', 'mean'),
        total_words=('word_count', 'sum')
    ).reset_index()
    print(rif_summary.to_string(index=False))

if __name__ == "__main__":
    run_validation()
