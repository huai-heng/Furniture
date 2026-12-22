import { Route, Routes } from 'react-router-dom';

export default function App() {
  return (
    <main className="flex min-h-screen items-center justify-center px-6">
      <section className="max-w-xl text-center">
        <p className="font-en text-sm uppercase tracking-[0.2em] text-gold-text">
          QIMU · M1-01 Scaffold
        </p>
        <h1 className="mt-4 font-serif text-4xl text-wood-900">栖木 QIMU 企业家居官网</h1>
        <p className="mt-4 text-base leading-7 text-ink-light">
          M1-01 工程占位页：设计令牌与 Tailwind 已接入；首页 F-01 的 10 个区块还原、7
          国语言与 SSG 将于 M1-05 / M1-06 落地。
        </p>
        <Routes>
          <Route path="*" element={<p className="mt-6 text-sm text-ink-muted">页面建设中</p>} />
        </Routes>
      </section>
    </main>
  );
}
