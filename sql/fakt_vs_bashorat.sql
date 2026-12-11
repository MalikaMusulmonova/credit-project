WITH fakt AS (
  SELECT district_name AS district,
         SUM(NULLIF(contract_amount_equivalent, '')::numeric) AS fakt_summa
  FROM credit_data_clean
  WHERE DATE_TRUNC('month', TO_DATE(NULLIF(issue_date, ''), 'DD.MM.YYYY')) =
        (SELECT DATE_TRUNC('month', MAX(TO_DATE(NULLIF(issue_date, ''), 'DD.MM.YYYY')))
         FROM credit_data_clean)
  GROUP BY district_name
)
SELECT f.district,
       k.fakt_summa,
       f.bashorat_summa,
       f.oy,
       f.yaratilgan_vaqt
FROM credit_forecast f
LEFT JOIN fakt k ON k.district = f.district