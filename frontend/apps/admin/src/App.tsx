import { ConfigProvider, Result } from 'antd';
import zhCN from 'antd/locale/zh_CN';
import { Route, Routes } from 'react-router-dom';

function Placeholder() {
  return (
    <div className="admin-placeholder">
      <Result
        status="info"
        title="栖木 QIMU 后台管理 · M1-01 工程占位"
        subTitle="顶部 10 项一级导航（A-01～A-10）、RBAC 动态菜单与列表/表单明细页将于 M2-03 / M2-04 落地。"
      />
    </div>
  );
}

export default function App() {
  return (
    <ConfigProvider
      locale={zhCN}
      theme={{ token: { colorPrimary: '#876737', borderRadius: 6 } }}
    >
      <Routes>
        <Route path="*" element={<Placeholder />} />
      </Routes>
    </ConfigProvider>
  );
}
