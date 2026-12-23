<!-- markdownlint-disable-next-line -->
<div align="center">

  <!-- markdownlint-disable-next-line -->
  # liuzheng's blog

  liuzheng 的个人博客与作品集，源码托管于 GitHub Pages，在线访问：[https://ilz.me](https://ilz.me)。

  本项目基于 [al-folio](https://github.com/alshedivat/al-folio) 构建，使用 Jekyll 和 Tailwind CSS，包含博客文章、项目、课程、图书与学术论文等内容。

  [**Live Demo** →][demo]

  [![Devices Mockup](https://chirpy-img.netlify.app/commons/devices-mockup.png)][demo]

</div>

## 本地开发

确保已安装 Ruby、Bundler 和 Node.js。

```bash
bundle install
npm install
bundle exec jekyll serve --livereload
```

本地预览地址通常为 `http://127.0.0.1:4000/`。

## 构建与检查

```bash
bundle exec jekyll build
npm run lint:prettier
npm run lint:style-contract
```

## 部署

仓库使用 GitHub Pages 部署。内容更新合并到默认分支后，由 GitHub Actions 自动构建并发布到 [ilz.me](https://ilz.me)。

## 内容目录

- 博客文章：[_posts](_posts)
- 项目展示：[_projects](_projects)
- 课程资料：[_teachings](_teachings)
- 图书记录：[_books](_books)
- 论文文献：[_bibliography](_bibliography)
- 网站配置：[_config.yml](_config.yml)

## 许可证

本站源码遵循仓库中的 [MIT License](LICENSE)。页面所含文章、项目与个人作品的版权归原作者所有。

## 致谢

- [al-folio](https://github.com/alshedivat/al-folio)
- [Jekyll](https://jekyllrb.com/) 
- [GitHub Pages](https://pages.github.com/)

[demo]: https://cotes2020.github.io/chirpy-demo/
