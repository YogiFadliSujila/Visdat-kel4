-- Skema tabel utama dashboard.
-- Jalankan sekali di Supabase SQL Editor, atau biarkan upload_to_supabase.py
-- mengeksekusinya otomatis sebelum proses upload.

CREATE TABLE IF NOT EXISTS public.logistics_shipments (
    row_id            integer PRIMARY KEY,
    order_id          text NOT NULL,
    order_date        date NOT NULL,
    ship_date         date NOT NULL,
    order_year        integer NOT NULL,
    lead_time_days    integer NOT NULL,
    ship_mode         text NOT NULL,
    segment           text NOT NULL,
    country           text NOT NULL,
    region            text NOT NULL,
    state             text NOT NULL,
    city              text NOT NULL,
    postal_code       text,
    category          text NOT NULL,
    sub_category      text NOT NULL,
    product_name      text NOT NULL,
    sales             numeric(12,4) NOT NULL,
    quantity          integer NOT NULL,
    discount          numeric(12,4) NOT NULL,
    profit            numeric(12,4) NOT NULL,
    profit_margin_pct numeric(10,4) NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_logistics_shipments_year_region
    ON public.logistics_shipments (order_year, region);
