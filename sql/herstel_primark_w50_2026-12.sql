-- Herstel Primark W50 (eenmalig, 07-12-2026)
--
-- Probleem: in de weekrun van 07-12 kwamen 268 Primark-artikelen dubbel binnen:
-- naast /p/<slug> (eigen sleutel) ook als /c/<categorie>/<slug> met een URL-hash
-- als sleutel; 87 daarvan met een prijs in centen (EUR 9,00 -> 900). Gevolg:
-- 1379 i.p.v. 1111 artikelen en een prijsindex van 3414 (heren/sokken).
-- Codefix: PR #49 (jsonscan.zonder_slugdubbelen).
--
-- Vooraf vastgesteld: alle 268 sleutels zijn alleen in W50 gezien
-- (first_seen = 2026-12-07, geen andere weekfoto's, alleen 'new'-events).
-- Dit script verwijdert ze en bouwt weekly_stats voor Primark W50 opnieuw op
-- met dezelfde berekening als process_staging. Andere bronnen en weken blijven
-- onaangeroerd. Back-up in bak_primark_2026_12_*.

begin;

create table bak_primark_2026_12_weekly_articles as
  select * from weekly_articles where retailer_id = 'primark' and week = '2026-12-07';
create table bak_primark_2026_12_weekly_stats as
  select * from weekly_stats where retailer_id = 'primark' and week = '2026-12-07';
create table bak_primark_2026_12_products as
  select * from products where retailer_id = 'primark' and first_seen = '2026-12-07';
create table bak_primark_2026_12_price_events as
  select * from price_events where retailer_id = 'primark' and week = '2026-12-07';
create table bak_primark_2026_12_scrape_runs as
  select * from scrape_runs where retailer_id = 'primark' and week = '2026-12-07';

create temp table _k on commit drop as
  select product_key from weekly_articles
  where retailer_id = 'primark' and week = '2026-12-07' and url like '%/nl-nl/c/%';

delete from price_events  where retailer_id = 'primark' and product_key in (select product_key from _k);
delete from weekly_articles where retailer_id = 'primark' and product_key in (select product_key from _k);
delete from products       where retailer_id = 'primark' and product_key in (select product_key from _k);

delete from weekly_stats where retailer_id = 'primark' and week = '2026-12-07';
insert into weekly_stats (retailer_id, week, audience, product_type,
  active_count, new_count, gone_count,
  price_min, price_p25, price_median, price_p75, price_p90, price_avg,
  sale_share, avg_discount_pct,
  unit_price_median, unit_price_p25, multipack_share)
with snap as (
  select audience, product_type, current_price as price, current_was_price as was_price,
         greatest(coalesce(pack_size, 1), 1) as pack_size, first_seen
  from products
  where retailer_id = 'primark' and status = 'active'
), snap_g as (
  select audience, product_type,
    count(*)::int as active_count,
    (count(*) filter (where first_seen = date '2026-12-07'))::int as new_count,
    min(price) as price_min,
    percentile_cont(0.25) within group (order by price) as price_p25,
    percentile_cont(0.50) within group (order by price) as price_median,
    percentile_cont(0.75) within group (order by price) as price_p75,
    percentile_cont(0.90) within group (order by price) as price_p90,
    round(avg(price), 2) as price_avg,
    round(avg(case when was_price is not null and price is not null and was_price > price
                   then 1 else 0 end)::numeric, 4) as sale_share,
    round(avg(case when was_price is not null and price is not null and was_price > price
                   then (was_price - price) / was_price * 100 end)::numeric, 1) as avg_discount_pct,
    round(percentile_cont(0.50) within group (order by price / pack_size)::numeric, 2)
      as unit_price_median,
    round(percentile_cont(0.25) within group (order by price / pack_size)::numeric, 2)
      as unit_price_p25,
    round(avg(case when pack_size > 1 then 1 else 0 end)::numeric, 4) as multipack_share
  from snap
  group by 1, 2
), gone_g as (
  select p.audience, p.product_type, count(*)::int as gone_count
  from price_events e
  join products p on p.retailer_id = e.retailer_id and p.product_key = e.product_key
  where e.retailer_id = 'primark' and e.week = date '2026-12-07' and e.event = 'gone'
  group by 1, 2
)
select 'primark', date '2026-12-07',
       coalesce(sg.audience, gg.audience),
       coalesce(sg.product_type, gg.product_type),
       coalesce(sg.active_count, 0),
       coalesce(sg.new_count, 0),
       coalesce(gg.gone_count, 0),
       sg.price_min, sg.price_p25, sg.price_median, sg.price_p75, sg.price_p90,
       sg.price_avg, sg.sale_share, sg.avg_discount_pct,
       sg.unit_price_median, sg.unit_price_p25, sg.multipack_share
from snap_g sg
full join gone_g gg using (audience, product_type);

update scrape_runs
set products_found = (select count(*) from weekly_articles
                      where retailer_id = 'primark' and week = '2026-12-07'),
    note = jsonb_set(jsonb_set(note::jsonb,
             '{products}', to_jsonb((select count(*) from weekly_articles
                                     where retailer_id = 'primark' and week = '2026-12-07'))),
             '{new}', to_jsonb((select count(*) from price_events
                                where retailer_id = 'primark' and week = '2026-12-07'
                                  and event = 'new')))::text
where retailer_id = 'primark' and week = '2026-12-07';

commit;

-- Terugdraaien: rijen uit bak_primark_2026_12_* terugzetten in de
-- gelijknamige tabellen (eerst de W50-rijen van Primark daar verwijderen).
