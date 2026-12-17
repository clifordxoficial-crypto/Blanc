-- Painel administrativo: status de atendimento e leitura/atualização restritas à equipe.

ALTER TABLE public.orcamentos ADD COLUMN IF NOT EXISTS status TEXT NOT NULL DEFAULT 'novo';
ALTER TABLE public.orcamentos ADD COLUMN IF NOT EXISTS updated_at TIMESTAMPTZ NOT NULL DEFAULT now();

DO $$
BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_constraint WHERE conname = 'orcamentos_status_check') THEN
    ALTER TABLE public.orcamentos
      ADD CONSTRAINT orcamentos_status_check CHECK (status IN ('novo', 'em_atendimento', 'concluido'));
  END IF;
END $$;

ALTER TABLE public.orcamentos ENABLE ROW LEVEL SECURITY;

REVOKE ALL ON public.orcamentos FROM anon;
GRANT INSERT ON public.orcamentos TO anon;
GRANT SELECT, UPDATE ON public.orcamentos TO authenticated;

DROP POLICY IF EXISTS "Admin pode ler orcamentos" ON public.orcamentos;
CREATE POLICY "Admin pode ler orcamentos"
  ON public.orcamentos
  FOR SELECT
  TO authenticated
  USING ((auth.jwt() -> 'app_metadata' ->> 'role') = 'admin');

DROP POLICY IF EXISTS "Admin pode atualizar orcamentos" ON public.orcamentos;
CREATE POLICY "Admin pode atualizar orcamentos"
  ON public.orcamentos
  FOR UPDATE
  TO authenticated
  USING ((auth.jwt() -> 'app_metadata' ->> 'role') = 'admin')
  WITH CHECK ((auth.jwt() -> 'app_metadata' ->> 'role') = 'admin');

CREATE INDEX IF NOT EXISTS orcamentos_status_idx ON public.orcamentos (status);
