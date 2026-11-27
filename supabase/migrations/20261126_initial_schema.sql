CREATE TABLE IF NOT EXISTS public.orcamentos (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  nome text NOT NULL,
  instituicao text,
  email text NOT NULL,
  telefone text,
  interesse text NOT NULL,
  mensagem text NOT NULL,
  catalogo text,
  created_at timestamptz NOT NULL DEFAULT now()
);

ALTER TABLE public.orcamentos ENABLE ROW LEVEL SECURITY;

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_policies
    WHERE schemaname = 'public'
      AND tablename = 'orcamentos'
      AND policyname = 'Permitir envio de orcamento'
  ) THEN
    CREATE POLICY "Permitir envio de orcamento"
      ON public.orcamentos
      FOR INSERT
      WITH CHECK (true);
  END IF;
END $$;

GRANT INSERT ON public.orcamentos TO anon;
GRANT INSERT ON public.orcamentos TO authenticated;

CREATE INDEX IF NOT EXISTS orcamentos_created_at_idx
  ON public.orcamentos (created_at DESC);
