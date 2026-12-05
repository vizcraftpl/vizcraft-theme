# The Vizcraft WPF styles on common controls, without a build: Windows PowerShell 5.1 (it runs on .NET Framework,
# which includes WPF).   Run:  powershell -STA -File wpf\Demo.ps1  [-Light] [-Shot out.png]
param([string]$Shot, [switch]$Light)
Add-Type -AssemblyName PresentationFramework, PresentationCore, WindowsBase
$file = if ($Light) { "VizcraftLight.xaml" } else { "VizcraftDark.xaml" }
$dictUri = ([Uri](Join-Path $PSScriptRoot $file)).AbsoluteUri

$xaml = @'
<Grid xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" Margin="16">
  <Grid.Resources>
    <ResourceDictionary><ResourceDictionary.MergedDictionaries>
      <ResourceDictionary Source="DICT"/>
    </ResourceDictionary.MergedDictionaries></ResourceDictionary>
  </Grid.Resources>
  <Grid.RowDefinitions><RowDefinition Height="Auto"/><RowDefinition Height="*"/><RowDefinition Height="Auto"/></Grid.RowDefinitions>
  <Grid.ColumnDefinitions><ColumnDefinition/><ColumnDefinition/></Grid.ColumnDefinitions>
  <TextBlock Grid.ColumnSpan="2" FontSize="26" FontWeight="Bold" Margin="0,0,0,12">
    <Run Text="vizcraft" FontFamily="{StaticResource VzDisplayFont}"/><Run Text=".pl" FontFamily="{StaticResource VzDisplayFont}" Foreground="{StaticResource VzCyanBrush}"/>
  </TextBlock>
  <Border Grid.Row="1" Style="{StaticResource VzCard}" Margin="0,0,8,0">
    <StackPanel>
      <TextBlock Text="REPORT" Style="{StaticResource VzTitle}" Margin="0,0,0,8"/>
      <StackPanel Orientation="Horizontal" Margin="0,0,0,8">
        <ToggleButton Style="{StaticResource VzToggle}" IsChecked="True" Content="Quarter" Margin="0,0,6,0"/>
        <ToggleButton Style="{StaticResource VzToggle}" Content="Year"/>
      </StackPanel>
      <TextBox Text="Sales overview" Margin="0,0,0,8"/>
      <CheckBox Content="Export PDF" IsChecked="True" Margin="0,0,0,8"/>
      <ProgressBar Value="62"/>
    </StackPanel>
  </Border>
  <Border Grid.Row="1" Grid.Column="1" Style="{StaticResource VzActiveCard}" Margin="8,0,0,0">
    <StackPanel>
      <TextBlock Text="Datasets" Style="{StaticResource VzMuted}" Margin="0,0,0,8"/>
      <TextBlock Text="sales.parquet" Margin="0,4"/>
      <TextBlock Text="inventory.csv" Margin="0,4"/>
      <TextBlock Text="finance.xlsx" Margin="0,4"/>
    </StackPanel>
  </Border>
  <DockPanel Grid.Row="2" Grid.ColumnSpan="2" Margin="0,14,0,0" LastChildFill="False">
    <Button Content="Open…" DockPanel.Dock="Left"/>
    <Button Content="Cancel" IsEnabled="False" Margin="8,0,0,0" DockPanel.Dock="Left"/>
    <Button Content="Publish" Style="{StaticResource VzPrimaryButton}" DockPanel.Dock="Right"/>
  </DockPanel>
</Grid>
'@
$content = [Windows.Markup.XamlReader]::Parse($xaml.Replace("DICT", $dictUri))
$win = New-Object Windows.Window
$win.Title = "Vizcraft WPF theme"; $win.Width = 640; $win.Height = 440
$win.Background = $content.Resources["VzBgBrush"]
$win.Foreground = $content.Resources["VzTextBrush"]
$win.FontFamily = $content.Resources["VzFont"]
$win.FontSize = 14
$win.Content = $content

if ($Shot) {   # render off-screen to a PNG
    $win.Left = -10000; $win.ShowInTaskbar = $false; $win.Show()
    $win.UpdateLayout()
    $w = [int]$content.ActualWidth + 32; $h = [int]$content.ActualHeight + 32
    $bmp = New-Object Windows.Media.Imaging.RenderTargetBitmap $w, $h, 96, 96, ([Windows.Media.PixelFormats]::Pbgra32)
    $bmp.Render($win.Content.Parent)
    $vis = New-Object Windows.Media.DrawingVisual
    $ctx = $vis.RenderOpen()
    $ctx.DrawRectangle($win.Background, $null, (New-Object Windows.Rect 0, 0, $w, $h))
    $ctx.DrawRectangle((New-Object Windows.Media.VisualBrush $content), $null, (New-Object Windows.Rect 16, 16, $content.ActualWidth, $content.ActualHeight))
    $ctx.Close()
    $bmp = New-Object Windows.Media.Imaging.RenderTargetBitmap $w, $h, 96, 96, ([Windows.Media.PixelFormats]::Pbgra32)
    $bmp.Render($vis)
    $enc = New-Object Windows.Media.Imaging.PngBitmapEncoder
    $enc.Frames.Add([Windows.Media.Imaging.BitmapFrame]::Create([Windows.Media.Imaging.BitmapSource]$bmp))
    $fs = [IO.File]::Create($Shot); $enc.Save($fs); $fs.Close()
    $win.Close()
} else {
    $win.ShowDialog() | Out-Null
}
