SELECT
  district_name,
  credit_type,
  credit_source,
  client_industry,
  TO_DATE(NULLIF(issue_date, ''), 'DD.MM.YYYY') AS sana,
  NULLIF(contract_amount_equivalent, '')::numeric AS summa,
  NULLIF(overdue_rate, '')::numeric AS overdue,
  NULLIF(credit_rate, '')::numeric AS foiz
FROM credit_data_clean